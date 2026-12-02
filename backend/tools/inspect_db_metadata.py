"""Read-only PostgreSQL metadata inspector for migration baseline work.

This module is deliberately independent of the FastAPI application.  It must
not import ``app.main``, ``app.database``, Alembic, or application models.

The inspector is intentionally fail-closed:

* the connection URL is accepted only from ORMP_INSPECTOR_DATABASE_URL;
* the expected database and server identity are required separately;
* the server identity must be verified using either PostgreSQL's cluster
  system identifier or an explicitly configured cluster_name;
* inspection runs inside a READ ONLY transaction; and
* all SQL is static and limited to the catalog and migration-relevant
  aggregate queries below.

The script is not a migration tool and contains no DDL, DML, commit, or
application-startup path.
"""

from __future__ import annotations

import json
import hashlib
import ipaddress
import os
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Iterable, Mapping, Sequence
from uuid import UUID
from types import MappingProxyType

import psycopg


APP_SCHEMA = "public"
DATABASE_URL_ENV = "ORMP_INSPECTOR_DATABASE_URL"
EXPECTED_DATABASE_ENV = "ORMP_INSPECTOR_EXPECTED_DATABASE"
EXPECTED_SERVER_IDENTITY_ENV = "ORMP_INSPECTOR_EXPECTED_SERVER_IDENTITY"
SERVER_IDENTITY_KIND_ENV = "ORMP_INSPECTOR_SERVER_IDENTITY_KIND"
EXPECTED_SYSTEM_IDENTIFIER_ENV = "ORMP_INSPECTOR_EXPECTED_SYSTEM_IDENTIFIER"
EXPECTED_CLUSTER_NAME_ENV = "ORMP_INSPECTOR_EXPECTED_CLUSTER_NAME"
EXPECTED_SERVER_ADDRESS_ENV = "ORMP_INSPECTOR_EXPECTED_SERVER_ADDRESS"
CONNECT_TIMEOUT_ENV = "ORMP_INSPECTOR_CONNECT_TIMEOUT_SECONDS"
CLUSTER_NAME_APPROVED_ENV = "ORMP_INSPECTOR_CLUSTER_NAME_CENTRALLY_CONTROLLED"

SERVER_IDENTITY_KINDS = frozenset({"system_identifier", "cluster_name"})
IDENTIFIER_RE = re.compile(r"^[a-z_][a-z0-9_]*$")
NUMBER_RE = re.compile(r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?")
MISSING = object()

RELEVANT_TABLES = (
    "users",
    "engineers",
    "schedules",
    "visa_details",
    "missed_schedules",
    "engineer_deletion_requests",
    "company_settings",
    "audit_logs",
    "delete_requests",
    "user_companies",
    "review_tasks",
    "company_theme_settings",
    "companies",
)

# These are source-defined values, not newly approved business vocabulary.
# Legacy/current roles come from the role-renaming migration and frontend role
# type; theme keys come from the existing frontend theme presets and startup
# constraint history. Values outside these sets are counted only as unknown.
RECOGNIZED_ROLES = frozenset(
    {
        "Global Admin",
        "Main Admin",
        "Company Admin",
        "Manager",
        "Resource Manager",
        "Ops Executive",
        "Field Engineer",
        "Engineer",
        "Viewer",
    }
)
RECOGNIZED_THEME_KEYS = frozenset(
    {"lam", "axcelis", "vishay", "default", "cobalt", "emerald", "copper", "amethyst"}
)

AGGREGATE_TABLE_SQL = MappingProxyType(
    {name: f'"{APP_SCHEMA}"."{name}"' for name in RELEVANT_TABLES}
)

TRANSACTION_CONTROL_SQL = MappingProxyType(
    {
        "begin_read_only": "BEGIN READ ONLY",
        "statement_timeout": "SET LOCAL statement_timeout = '15s'",
        "lock_timeout": "SET LOCAL lock_timeout = '2s'",
    }
)

RELEVANT_COLUMNS = {
    "users": (
        "engineer_id",
        "username",
        "avatar_url",
        "goes_by",
        "must_change_password",
        "temp_password_expires_at",
        "company_id",
        "role",
    ),
    "engineers": ("avatar_url", "level", "goes_by"),
    "schedules": (
        "owner_id",
        "comment_status",
        "comment_adressal",
        "remarks",
    ),
    "visa_details": ("owner_id", "comments", "comment_status"),
    "missed_schedules": (
        "delay_reason",
        "delay_responsible",
        "delay_comment",
    ),
    "engineer_deletion_requests": ("engineer_id",),
    "user_companies": ("user_id", "company_id"),
    "company_theme_settings": ("theme_key",),
}

RELEVANT_CONSTRAINTS = frozenset(
    {
        "chk_missed_schedules_delay_responsible",
        "company_theme_settings_theme_key_check",
        "schedules_owner_id_fkey",
        "visa_details_owner_id_fkey",
    }
)

RELEVANT_INDEXES = frozenset(
    {
        "ix_users_username",
        "idx_users_username",
        "idx_users_engineer_id",
        "idx_schedules_owner_id",
        "idx_visa_details_owner_id",
    }
)


class InspectorError(RuntimeError):
    """An expected, sanitized inspector failure."""


@dataclass(frozen=True)
class InspectorConfig:
    database_url: str
    expected_database: str
    expected_server_identity: str
    server_identity_kind: str
    expected_system_identifier: str
    expected_cluster_name: str | None
    expected_server_address: str | None
    connect_timeout: int


def _required_env(name: str) -> str:
    value = os.environ.get(name)
    if not value or not value.strip():
        raise InspectorError(f"missing required configuration: {name}")
    return value.strip()


def _optional_env(name: str) -> str | None:
    value = os.environ.get(name)
    return value.strip() if value and value.strip() else None


def _required_timeout(name: str) -> int:
    value = _required_env(name)
    try:
        timeout = int(value)
    except ValueError:
        raise InspectorError(f"{name} must be an integer number of seconds") from None
    if not 1 <= timeout <= 120:
        raise InspectorError(f"{name} must be between 1 and 120 seconds")
    return timeout


def _normalize_ip(value: str, name: str) -> str:
    try:
        return str(ipaddress.ip_address(value))
    except ValueError:
        raise InspectorError(f"{name} must be a valid IP address") from None


def load_config() -> InspectorConfig:
    """Load non-CLI configuration without logging any secret value."""

    database_url = _required_env(DATABASE_URL_ENV)
    expected_database = _required_env(EXPECTED_DATABASE_ENV)
    expected_identity = _required_env(EXPECTED_SERVER_IDENTITY_ENV)
    identity_kind = _required_env(SERVER_IDENTITY_KIND_ENV).lower()
    expected_system_identifier = expected_identity
    expected_cluster_name = _optional_env(EXPECTED_CLUSTER_NAME_ENV)

    if identity_kind not in SERVER_IDENTITY_KINDS:
        allowed = ", ".join(sorted(SERVER_IDENTITY_KINDS))
        raise InspectorError(
            f"{SERVER_IDENTITY_KIND_ENV} must be one of: {allowed}"
        )

    if identity_kind == "cluster_name":
        expected_system_identifier = _required_env(EXPECTED_SYSTEM_IDENTIFIER_ENV)
        if os.environ.get(CLUSTER_NAME_APPROVED_ENV, "").strip().lower() != "true":
            raise InspectorError(
                f"{CLUSTER_NAME_APPROVED_ENV}=true is required for supplementary cluster_name verification"
            )
        expected_cluster_name = expected_identity

    if expected_cluster_name is not None and os.environ.get(
        CLUSTER_NAME_APPROVED_ENV, ""
    ).strip().lower() != "true":
        raise InspectorError(
            f"{CLUSTER_NAME_APPROVED_ENV}=true is required for cluster_name verification"
        )

    expected_server_address = _optional_env(EXPECTED_SERVER_ADDRESS_ENV)
    if expected_server_address:
        expected_server_address = _normalize_ip(
            expected_server_address, EXPECTED_SERVER_ADDRESS_ENV
        )

    # Reject non-PostgreSQL URLs without echoing the URL.
    if not database_url.startswith(("postgresql://", "postgres://")):
        raise InspectorError("database URL must use a PostgreSQL scheme")

    return InspectorConfig(
        database_url=database_url,
        expected_database=expected_database,
        expected_server_identity=expected_identity,
        server_identity_kind=identity_kind,
        expected_system_identifier=expected_system_identifier,
        expected_cluster_name=expected_cluster_name,
        expected_server_address=expected_server_address,
        connect_timeout=_required_timeout(CONNECT_TIMEOUT_ENV),
    )


def _safe_error(prefix: str, exc: BaseException) -> InspectorError:
    """Return an error that never includes driver details or credentials."""

    del exc
    return InspectorError(prefix)


def quote_fixed_identifier(name: str) -> str:
    """Quote an identifier only when it belongs to the fixed allowlist."""

    if name not in RELEVANT_TABLES or not IDENTIFIER_RE.fullmatch(name):
        raise InspectorError("aggregate identifier is not allowlisted")
    return f'"{APP_SCHEMA}"."{name}"'


_QUERY_SQL = {
    "target_identity": "SELECT current_database(), inet_server_addr()",
    "system_identifier": "SELECT system_identifier::text FROM pg_control_system()",
    "cluster_name": "SELECT NULLIF(current_setting('cluster_name', true), '')",
    "alembic_presence": "SELECT to_regclass('public.alembic_version') IS NOT NULL",
    "alembic_versions": "SELECT version_num FROM public.alembic_version ORDER BY version_num",
    "table_columns": """
        SELECT table_name, column_name, data_type, udt_name,
               character_maximum_length, is_nullable, column_default
        FROM information_schema.columns
        JOIN information_schema.tables USING (table_schema, table_name)
        WHERE table_schema = %s
          AND table_type IN ('BASE TABLE', 'FOREIGN TABLE')
        ORDER BY table_name, ordinal_position
        """,
    "constraints": """
        SELECT c.conname, c.contype, ns.nspname, rel.relname,
               c.condeferrable, c.condeferred,
               CASE c.confdeltype
                 WHEN 'a' THEN 'NO ACTION' WHEN 'r' THEN 'RESTRICT'
                 WHEN 'c' THEN 'CASCADE' WHEN 'n' THEN 'SET NULL'
                 WHEN 'd' THEN 'SET DEFAULT' ELSE NULL END,
               CASE c.confupdtype
                 WHEN 'a' THEN 'NO ACTION' WHEN 'r' THEN 'RESTRICT'
                 WHEN 'c' THEN 'CASCADE' WHEN 'n' THEN 'SET NULL'
                 WHEN 'd' THEN 'SET DEFAULT' ELSE NULL END,
               pg_get_constraintdef(c.oid, true)
        FROM pg_constraint c
        JOIN pg_class rel ON rel.oid = c.conrelid
        JOIN pg_namespace ns ON ns.oid = rel.relnamespace
        WHERE ns.nspname = %s
        ORDER BY rel.relname, c.conname
        """,
    "indexes": """
        SELECT ns.nspname, tbl.relname, idx.relname, i.indisunique,
               am.amname, pg_get_indexdef(i.indexrelid),
               pg_get_expr(i.indpred, i.indrelid)
        FROM pg_index i
        JOIN pg_class idx ON idx.oid = i.indexrelid
        JOIN pg_class tbl ON tbl.oid = i.indrelid
        JOIN pg_namespace ns ON ns.oid = tbl.relnamespace
        JOIN pg_am am ON am.oid = idx.relam
        WHERE ns.nspname = %s
        ORDER BY tbl.relname, idx.relname
        """,
    "usernames": """
        SELECT count(*) FILTER (WHERE username IS NULL),
               count(*) FILTER (WHERE username IS NOT NULL),
               count(*) FILTER (WHERE username IS NOT NULL)
                 - count(DISTINCT username)
        FROM public.users
        """,
    "users_by_role": "SELECT role, count(*) FROM public.users GROUP BY role ORDER BY role",
    "users_with_company_id": "SELECT count(*) FROM public.users WHERE company_id IS NOT NULL",
    "user_company_relationships": "SELECT count(*) FROM public.user_companies",
    "orphan_user_company_relationships": """
        SELECT count(*)
        FROM public.user_companies uc
        LEFT JOIN public.users u ON u.user_id = uc.user_id
        LEFT JOIN public.companies c ON c.company_id = uc.company_id
        WHERE u.user_id IS NULL OR c.company_id IS NULL
        """,
    "theme_key_counts": """
        SELECT theme_key, count(*)
        FROM public.company_theme_settings
        GROUP BY theme_key
        ORDER BY theme_key
        """,
    "candidate_schedule_comment_backfill": """
        SELECT count(*)
        FROM public.schedules
        WHERE remarks IS NOT NULL
          AND btrim(remarks) <> ''
          AND comment_adressal IS NULL
          AND (comment_status IS NULL OR comment_status = 'UNADDRESSED')
        """,
    "orphan_schedule_owner": """
        SELECT count(*)
        FROM public.schedules s
        LEFT JOIN public.users u ON u.user_id = s.owner_id
        WHERE s.owner_id IS NOT NULL AND u.user_id IS NULL
        """,
    "orphan_visa_owner": """
        SELECT count(*)
        FROM public.visa_details v
        LEFT JOIN public.users u ON u.user_id = v.owner_id
        WHERE v.owner_id IS NOT NULL AND u.user_id IS NULL
        """,
    "engineer_level_lengths": """
        SELECT max(length(level)),
               count(*) FILTER (WHERE length(level) > 20)
        FROM public.engineers
        """,
}
_QUERY_SQL.update(
    {
        f"row_count:{table}": f"SELECT count(*) FROM {quote_fixed_identifier(table)}"
        for table in RELEVANT_TABLES
    }
)
QUERY_SQL = MappingProxyType(_QUERY_SQL)
del _QUERY_SQL


def _redact_sql_expression(expression: Any) -> str | None:
    """Preserve SQL structure while replacing literal values.

    PostgreSQL's catalog renderers return expressions, not executable input.
    Their literals can nevertheless contain sensitive values, so single-quoted,
    dollar-quoted, numeric, and comment bodies are replaced before output.
    Double-quoted identifiers are retained because they describe structure.
    """

    if expression is None:
        return None

    text = str(expression)
    output: list[str] = []
    index = 0
    while index < len(text):
        if text.startswith("--", index):
            newline = text.find("\n", index + 2)
            index = len(text) if newline == -1 else newline
            output.append("<comment>")
            continue
        if text.startswith("/*", index):
            end = text.find("*/", index + 2)
            index = len(text) if end == -1 else end + 2
            output.append("<comment>")
            continue
        if text[index] == "'":
            index += 1
            while index < len(text):
                if text[index] == "\\" and index + 1 < len(text):
                    index += 2
                elif text[index] == "'":
                    if index + 1 < len(text) and text[index + 1] == "'":
                        index += 2
                    else:
                        index += 1
                        break
                else:
                    index += 1
            output.append("<string>")
            continue
        if text[index] == "$":
            match = re.match(r"\$(?:[A-Za-z_][A-Za-z0-9_]*)?\$", text[index:])
            if match:
                delimiter = match.group(0)
                end = text.find(delimiter, index + len(delimiter))
                index = len(text) if end == -1 else end + len(delimiter)
                output.append("<string>")
                continue
        previous = text[index - 1] if index else ""
        if (text[index].isdigit() or text[index] == ".") and not (
            previous.isalnum() or previous == "_"
        ):
            match = NUMBER_RE.match(text[index:])
            if match:
                index += len(match.group(0))
                output.append("<number>")
                continue
        output.append(text[index])
        index += 1
    return " ".join("".join(output).split())


def _expression_metadata(expression: Any) -> dict[str, str] | None:
    redacted = _redact_sql_expression(expression)
    if redacted is None:
        return None
    digest = hashlib.sha256(redacted.encode("utf-8")).hexdigest()
    return {"redacted": redacted, "shape_sha256": digest}


def _approved_query(query_id: str) -> str:
    try:
        sql = QUERY_SQL[query_id]
    except KeyError:
        raise InspectorError("unknown metadata query is not allowlisted") from None
    if not sql.lstrip().upper().startswith("SELECT "):
        raise InspectorError("registered metadata query is not read-only")
    return sql


def _fetchone(
    cur: psycopg.Cursor[Any], query_id: str, params: Sequence[Any] = ()
) -> tuple[Any, ...]:
    sql = _approved_query(query_id)
    try:
        cur.execute(sql, params)
        row = cur.fetchone()
    except Exception as exc:  # Driver text can contain connection details.
        raise _safe_error("approved metadata query failed", exc) from None
    if row is None:
        raise InspectorError("approved metadata query returned no row")
    return tuple(row)


def _fetchall(
    cur: psycopg.Cursor[Any], query_id: str, params: Sequence[Any] = ()
) -> list[tuple[Any, ...]]:
    sql = _approved_query(query_id)
    try:
        cur.execute(sql, params)
        return [tuple(row) for row in cur.fetchall()]
    except Exception as exc:  # Driver text can contain connection details.
        raise _safe_error("approved metadata query failed", exc) from None


def _execute(cur: psycopg.Cursor[Any], statement_id: str) -> None:
    try:
        sql = TRANSACTION_CONTROL_SQL[statement_id]
    except KeyError:
        raise InspectorError("unknown transaction statement is not allowlisted") from None
    try:
        cur.execute(sql)
    except Exception as exc:
        raise _safe_error("read-only transaction setup failed", exc) from None


def _verify_target(cur: psycopg.Cursor[Any], config: InspectorConfig) -> None:
    database_name, server_address = _fetchone(
        cur,
        "target_identity",
    )
    if database_name != config.expected_database:
        raise InspectorError("connected database does not match the approved target")

    # system_identifier is the required primary database identity. It identifies
    # a PostgreSQL cluster, not a particular endpoint, primary/replica role, or
    # AWS resource. It can also be affected by cloning/reinitialization.
    try:
        system_identifier = _fetchone(
            cur,
            "system_identifier",
        )[0]
    except InspectorError:
        raise InspectorError(
            "approved PostgreSQL system identifier could not be verified"
        ) from None
    if system_identifier is None or str(system_identifier) != config.expected_system_identifier:
        raise InspectorError("connected server does not match the approved system identity")

    if config.expected_cluster_name is not None:
        # cluster_name is supplementary only. It is mutable and meaningful as
        # an identity signal only when centrally controlled and unique.
        cluster_name = _fetchone(
            cur,
            "cluster_name",
        )[0]
        if cluster_name is None or str(cluster_name) != config.expected_cluster_name:
            raise InspectorError("connected server does not match the approved cluster name")

    # inet_server_addr() may be NULL for a Unix-socket connection. When an
    # independently approved endpoint address is configured, NULL or mismatch
    # fails closed. No AWS resource identity is inferred from this address.
    if config.expected_server_address is not None:
        if server_address is None:
            raise InspectorError("approved server address could not be verified")
        try:
            actual_address = str(ipaddress.ip_address(str(server_address)))
        except ValueError:
            raise InspectorError("connected server address could not be verified") from None
        if actual_address != config.expected_server_address:
            raise InspectorError("connected server does not match the approved endpoint")


def _collect_alembic_version(cur: psycopg.Cursor[Any]) -> dict[str, Any]:
    present = _fetchone(
        cur,
        "alembic_presence",
    )[0]
    if not present:
        return {"table_present": False, "versions": []}
    rows = _fetchall(cur, "alembic_versions")
    return {"table_present": True, "versions": [row[0] for row in rows]}


def _collect_tables_and_columns(cur: psycopg.Cursor[Any]) -> dict[str, Any]:
    rows = _fetchall(
        cur,
        "table_columns",
        (APP_SCHEMA,),
    )
    tables: dict[str, dict[str, Any]] = {}
    for table_name, column_name, data_type, udt_name, length, nullable, default in rows:
        table = tables.setdefault(table_name, {"present": True, "columns": []})
        table["columns"].append(
            {
                "name": column_name,
                "data_type": data_type,
                "udt_name": udt_name,
                "character_maximum_length": length,
                "nullable": nullable == "YES",
                "default": _expression_metadata(default),
            }
        )
    return tables


def _collect_constraints(cur: psycopg.Cursor[Any]) -> list[dict[str, Any]]:
    rows = _fetchall(
        cur,
        "constraints",
        (APP_SCHEMA,),
    )
    return [
        {
            "name": name,
            "type": contype,
            "schema": schema,
            "table": table,
            "deferrable": deferrable,
            "initially_deferred": deferred,
            "on_delete": on_delete,
            "on_update": on_update,
            "definition": _expression_metadata(definition),
        }
        for (
            name,
            contype,
            schema,
            table,
            deferrable,
            deferred,
            on_delete,
            on_update,
            definition,
        ) in rows
    ]


def _collect_indexes(cur: psycopg.Cursor[Any]) -> list[dict[str, Any]]:
    rows = _fetchall(
        cur,
        "indexes",
        (APP_SCHEMA,),
    )
    return [
        {
            "schema": schema,
            "table": table,
            "name": name,
            "unique": unique,
            "access_method": access_method,
            "definition": _expression_metadata(definition),
            "predicate": _expression_metadata(predicate),
        }
        for schema, table, name, unique, access_method, definition, predicate in rows
    ]


def _collect_presence(
    tables: Mapping[str, Any],
    constraints: Iterable[Mapping[str, Any]],
    indexes: Iterable[Mapping[str, Any]],
) -> dict[str, Any]:
    columns_by_table = {
        table: {column["name"] for column in data["columns"]}
        for table, data in tables.items()
    }
    constraint_names = {item["name"] for item in constraints}
    index_names = {item["name"] for item in indexes}
    return {
        "tables": {name: name in tables for name in RELEVANT_TABLES},
        "columns": {
            table: {
                column: column in columns_by_table.get(table, set())
                for column in columns
            }
            for table, columns in RELEVANT_COLUMNS.items()
        },
        "constraints": {
            name: name in constraint_names for name in sorted(RELEVANT_CONSTRAINTS)
        },
        "indexes": {
            name: name in index_names for name in sorted(RELEVANT_INDEXES)
        },
    }


def _table_present(tables: Mapping[str, Any], name: str) -> bool:
    return bool(tables.get(name, {}).get("present"))


def _column_present(
    tables: Mapping[str, Any], table: str, column: str
) -> bool:
    return column in {
        item["name"] for item in tables.get(table, {}).get("columns", [])
    }


def _collect_aggregates(
    cur: psycopg.Cursor[Any], tables: Mapping[str, Any]
) -> dict[str, Any]:
    result: dict[str, Any] = {}

    for table in RELEVANT_TABLES:
        if _table_present(tables, table):
            result["row_counts"] = result.get("row_counts", {})
            result["row_counts"][table] = _fetchone(
                cur, f"row_count:{table}"
            )[0]

    if _table_present(tables, "users"):
        if _column_present(tables, "users", "username"):
            result["usernames"] = _fetchone(
                cur,
                "usernames",
            )
            result["usernames"] = {
                "null_count": result["usernames"][0],
                "non_null_count": result["usernames"][1],
                "duplicate_extra_row_count": result["usernames"][2],
            }
        if _column_present(tables, "users", "role"):
            role_counts = {role: 0 for role in sorted(RECOGNIZED_ROLES)}
            unrecognized_role_count = 0
            for role, count in _fetchall(cur, "users_by_role"):
                if role in RECOGNIZED_ROLES:
                    role_counts[role] += count
                else:
                    unrecognized_role_count += count
            result["users_by_role"] = {
                "recognized": role_counts,
                "unrecognized_count": unrecognized_role_count,
            }
        if _column_present(tables, "users", "company_id"):
            result["users_with_company_id"] = _fetchone(
                cur,
                "users_with_company_id",
            )[0]

    if _table_present(tables, "user_companies"):
        result["user_company_relationships"] = _fetchone(
            cur, "user_company_relationships"
        )[0]
        if _table_present(tables, "users") and _table_present(tables, "companies"):
            result["orphan_user_company_relationships"] = _fetchone(
                cur,
                "orphan_user_company_relationships",
            )[0]

    if _table_present(tables, "company_theme_settings") and _column_present(
        tables, "company_theme_settings", "theme_key"
    ):
        theme_counts = {theme: 0 for theme in sorted(RECOGNIZED_THEME_KEYS)}
        unrecognized_theme_count = 0
        for theme_key, count in _fetchall(cur, "theme_key_counts"):
            if theme_key in RECOGNIZED_THEME_KEYS:
                theme_counts[theme_key] += count
            else:
                unrecognized_theme_count += count
        result["theme_key_counts"] = {
            "recognized": theme_counts,
            "unrecognized_count": unrecognized_theme_count,
        }

    if (
        _table_present(tables, "schedules")
        and _column_present(tables, "schedules", "remarks")
        and _column_present(tables, "schedules", "comment_adressal")
        and _column_present(tables, "schedules", "comment_status")
    ):
        result["candidate_schedule_comment_backfill"] = _fetchone(
            cur,
            "candidate_schedule_comment_backfill",
        )[0]

    if _table_present(tables, "schedules") and _column_present(
        tables, "schedules", "owner_id"
    ) and _table_present(tables, "users"):
        result["orphan_schedule_owner_count"] = _fetchone(
            cur,
            "orphan_schedule_owner",
        )[0]

    if _table_present(tables, "visa_details") and _column_present(
        tables, "visa_details", "owner_id"
    ) and _table_present(tables, "users"):
        result["orphan_visa_owner_count"] = _fetchone(
            cur,
            "orphan_visa_owner",
        )[0]

    if _table_present(tables, "engineers") and _column_present(
        tables, "engineers", "level"
    ):
        result["engineer_level_lengths"] = _fetchone(
            cur,
            "engineer_level_lengths",
        )
        result["engineer_level_lengths"] = {
            "maximum_length": result["engineer_level_lengths"][0],
            "over_20_char_count": result["engineer_level_lengths"][1],
        }

    return result


def _json_default(value: Any) -> Any:
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, (UUID, Decimal)):
        return str(value)
    raise TypeError(f"unsupported metadata value: {type(value).__name__}")


def inspect_database(config: InspectorConfig) -> dict[str, Any]:
    """Inspect one approved target without importing application code."""

    try:
        connection = psycopg.connect(
            config.database_url,
            connect_timeout=config.connect_timeout,
        )
    except Exception as exc:
        raise _safe_error("database connection failed", exc) from None

    try:
        with connection.cursor() as cur:
            _execute(cur, "begin_read_only")
            _execute(cur, "statement_timeout")
            _execute(cur, "lock_timeout")
            _verify_target(cur, config)

            tables = _collect_tables_and_columns(cur)
            constraints = _collect_constraints(cur)
            indexes = _collect_indexes(cur)
            return {
                "inspector_version": 1,
                "target": {
                    "database_name": config.expected_database,
                    "server_identity_kind": config.server_identity_kind,
                    "credentials_logged": False,
                },
                "schema_metadata": {
                    "alembic_version": _collect_alembic_version(cur),
                    "tables": tables,
                    "constraints": constraints,
                    "indexes": indexes,
                    "relevant_object_presence": _collect_presence(
                        tables, constraints, indexes
                    ),
                },
                "aggregate_counts": _collect_aggregates(cur, tables),
            }
    except InspectorError:
        raise
    except Exception as exc:
        raise _safe_error("metadata inspection failed", exc) from None
    finally:
        # Never commit, even though the transaction is read-only.
        try:
            connection.rollback()
        except Exception:
            pass
        try:
            connection.close()
        except Exception:
            pass


def main() -> int:
    try:
        config = load_config()
        report = inspect_database(config)
        print(json.dumps(report, indent=2, default=_json_default))
        return 0
    except InspectorError as exc:
        print(f"inspector refused to run: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
