"""Fail-closed Alembic environment for the isolated fresh-RDS lineage.

This module intentionally has no dependency on the application, its database
module, its models, the legacy Alembic environment, or standalone migration
scripts. It is only activated by an explicitly authorized Alembic runner.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
import ipaddress
from typing import Any, Mapping, NamedTuple, Sequence

from alembic import context
from alembic.script import ScriptDirectory
from sqlalchemy import create_engine, pool, text
from sqlalchemy.engine import make_url


SCRIPT_DIRECTORY = Path(__file__).resolve().parent
FRESH_BRANCH_LABEL = "fresh_rds"
LEGACY_REVISION = "0001_add_engineer_account_fields"
VERSION_TABLE = "alembic_version"
VERSION_SCHEMA = "public"
# initdb installs the built-in PL/pgSQL extension in pg_catalog. It is the
# only extension allowed by the empty-target contract; every other extension
# remains unexpected regardless of its installation schema.
ALLOWED_EXTENSIONS = frozenset({("plpgsql", "pg_catalog")})
# These are PostgreSQL's built-in language entries, not deployment-specific
# procedural languages. Any additional language is treated as user state.
ALLOWED_PROCEDURAL_LANGUAGES = frozenset({"internal", "c", "sql", "plpgsql"})

# Only PostgreSQL system schemas are excluded. Any other schema/object makes a
# target without an Alembic version table non-empty and therefore unsafe.
CATALOG_SCHEMAS_SQL = """
SELECT n.nspname, has_schema_privilege(current_user, n.nspname, 'USAGE')
FROM pg_catalog.pg_namespace AS n
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname
"""

CATALOG_OBJECTS_SQL = """
SELECT n.nspname, c.relname, c.relkind, c.oid,
       c.relpersistence, c.relrowsecurity, c.relforcerowsecurity
FROM pg_catalog.pg_class AS c
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
  AND c.relkind IN ('r', 'p', 'v', 'm', 'f', 'S')
ORDER BY n.nspname, c.relname
"""

CATALOG_ROUTINES_SQL = """
SELECT n.nspname, p.proname, p.prokind
FROM pg_catalog.pg_proc AS p
JOIN pg_catalog.pg_namespace AS n ON n.oid = p.pronamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, p.proname
"""

CATALOG_TYPES_SQL = """
SELECT n.nspname, t.oid, t.typname, t.typtype, t.typrelid,
       t.typelem, t.typarray
FROM pg_catalog.pg_type AS t
JOIN pg_catalog.pg_namespace AS n ON n.oid = t.typnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, t.typname
"""

CATALOG_EXTENSIONS_SQL = """
SELECT e.extname, n.nspname
FROM pg_catalog.pg_extension AS e
JOIN pg_catalog.pg_namespace AS n ON n.oid = e.extnamespace
ORDER BY e.extname
"""

CATALOG_OPERATORS_SQL = """
SELECT n.nspname, o.oprname
FROM pg_catalog.pg_operator AS o
JOIN pg_catalog.pg_namespace AS n ON n.oid = o.oprnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, o.oprname
"""

CATALOG_OPERATOR_CLASSES_SQL = """
SELECT n.nspname, oc.opcname, am.amname
FROM pg_catalog.pg_opclass AS oc
JOIN pg_catalog.pg_namespace AS n ON n.oid = oc.opcnamespace
JOIN pg_catalog.pg_am AS am ON am.oid = oc.opcmethod
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, oc.opcname
"""

CATALOG_OPERATOR_FAMILIES_SQL = """
SELECT n.nspname, ofam.opfname, am.amname
FROM pg_catalog.pg_opfamily AS ofam
JOIN pg_catalog.pg_namespace AS n ON n.oid = ofam.opfnamespace
JOIN pg_catalog.pg_am AS am ON am.oid = ofam.opfmethod
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, ofam.opfname
"""

CATALOG_CASTS_SQL = """
SELECT s.nspname, t.nspname
FROM pg_catalog.pg_cast AS ca
JOIN pg_catalog.pg_type AS st ON st.oid = ca.castsource
JOIN pg_catalog.pg_namespace AS s ON s.oid = st.typnamespace
JOIN pg_catalog.pg_type AS tt ON tt.oid = ca.casttarget
JOIN pg_catalog.pg_namespace AS t ON t.oid = tt.typnamespace
WHERE (s.nspname NOT IN ('pg_catalog', 'information_schema')
       AND s.nspname NOT LIKE 'pg_toast%'
       AND s.nspname NOT LIKE 'pg_temp_%'
       AND s.nspname NOT LIKE 'pg_toast_temp_%')
   OR (t.nspname NOT IN ('pg_catalog', 'information_schema')
       AND t.nspname NOT LIKE 'pg_toast%'
       AND t.nspname NOT LIKE 'pg_temp_%'
       AND t.nspname NOT LIKE 'pg_toast_temp_%')
ORDER BY s.nspname, t.nspname
"""

CATALOG_CONVERSIONS_SQL = """
SELECT n.nspname, c.conname
FROM pg_catalog.pg_conversion AS c
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.connamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, c.conname
"""

CATALOG_FOREIGN_WRAPPERS_SQL = """
SELECT fdwname FROM pg_catalog.pg_foreign_data_wrapper ORDER BY fdwname
"""

CATALOG_LANGUAGES_SQL = """
SELECT lanname FROM pg_catalog.pg_language ORDER BY lanname
"""

CATALOG_TEXT_SEARCH_CONFIGS_SQL = """
SELECT n.nspname, c.cfgname
FROM pg_catalog.pg_ts_config AS c
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.cfgnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, c.cfgname
"""

CATALOG_TEXT_SEARCH_DICTIONARIES_SQL = """
SELECT n.nspname, d.dictname
FROM pg_catalog.pg_ts_dict AS d
JOIN pg_catalog.pg_namespace AS n ON n.oid = d.dictnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, d.dictname
"""

CATALOG_TEXT_SEARCH_PARSERS_SQL = """
SELECT n.nspname, p.prsname
FROM pg_catalog.pg_ts_parser AS p
JOIN pg_catalog.pg_namespace AS n ON n.oid = p.prsnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, p.prsname
"""

CATALOG_TEXT_SEARCH_TEMPLATES_SQL = """
SELECT n.nspname, t.tmplname
FROM pg_catalog.pg_ts_template AS t
JOIN pg_catalog.pg_namespace AS n ON n.oid = t.tmplnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, t.tmplname
"""

CATALOG_SUBSCRIPTIONS_SQL = """
SELECT subname FROM pg_catalog.pg_subscription ORDER BY subname
"""

CATALOG_STATISTICS_SQL = """
SELECT n.nspname, s.stxname
FROM pg_catalog.pg_statistic_ext AS s
JOIN pg_catalog.pg_namespace AS n ON n.oid = s.stxnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, s.stxname
"""

CATALOG_DEFAULT_PRIVILEGES_SQL = """
SELECT n.nspname, d.defaclobjtype
FROM pg_catalog.pg_default_acl AS d
LEFT JOIN pg_catalog.pg_namespace AS n ON n.oid = d.defaclnamespace
WHERE d.defaclnamespace IS NULL
   OR (n.nspname NOT IN ('pg_catalog', 'information_schema')
       AND n.nspname NOT LIKE 'pg_toast%'
       AND n.nspname NOT LIKE 'pg_temp_%'
       AND n.nspname NOT LIKE 'pg_toast_temp_%')
ORDER BY n.nspname, d.defaclobjtype
"""

CATALOG_REPLICATION_ORIGINS_SQL = """
SELECT roname FROM pg_catalog.pg_replication_origin ORDER BY roname
"""

CATALOG_TRANSFORMS_SQL = """
SELECT n.nspname, t.trftype::text
FROM pg_catalog.pg_transform AS t
JOIN pg_catalog.pg_type AS ty ON ty.oid = t.trftype
JOIN pg_catalog.pg_namespace AS n ON n.oid = ty.typnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, t.trftype
"""

CATALOG_COLLATIONS_SQL = """
SELECT n.nspname, c.collname
FROM pg_catalog.pg_collation AS c
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.collnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, c.collname
"""

CATALOG_EVENT_TRIGGERS_SQL = "SELECT evtname FROM pg_catalog.pg_event_trigger ORDER BY evtname"
CATALOG_FOREIGN_SERVERS_SQL = "SELECT srvname FROM pg_catalog.pg_foreign_server ORDER BY srvname"
CATALOG_PUBLICATIONS_SQL = "SELECT pubname FROM pg_catalog.pg_publication ORDER BY pubname"
CATALOG_TRIGGERS_SQL = """
SELECT n.nspname, c.relname, t.tgname, t.tgisinternal
FROM pg_catalog.pg_trigger AS t
JOIN pg_catalog.pg_class AS c ON c.oid = t.tgrelid
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, c.relname, t.tgname
"""

CATALOG_RULES_SQL = """
SELECT n.nspname, c.relname, r.rulename
FROM pg_catalog.pg_rewrite AS r
JOIN pg_catalog.pg_class AS c ON c.oid = r.ev_class
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
  AND r.rulename <> '_RETURN'
ORDER BY n.nspname, c.relname, r.rulename
"""

CATALOG_POLICIES_SQL = """
SELECT n.nspname, c.relname, p.polname
FROM pg_catalog.pg_policy AS p
JOIN pg_catalog.pg_class AS c ON c.oid = p.polrelid
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema')
  AND n.nspname NOT LIKE 'pg_toast%'
  AND n.nspname NOT LIKE 'pg_temp_%'
  AND n.nspname NOT LIKE 'pg_toast_temp_%'
ORDER BY n.nspname, c.relname, p.polname
"""

VERSION_COLUMNS_SQL = """
SELECT a.attname, pg_catalog.format_type(a.atttypid, a.atttypmod),
       a.attnotnull, a.attnum, a.attidentity, a.attgenerated
FROM pg_catalog.pg_attribute AS a
JOIN pg_catalog.pg_class AS c ON c.oid = a.attrelid
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname = 'public'
  AND c.relname = 'alembic_version'
  AND a.attnum > 0
  AND NOT a.attisdropped
ORDER BY a.attnum
"""

VERSION_DEFAULTS_SQL = """
SELECT a.attnum
FROM pg_catalog.pg_attrdef AS d
JOIN pg_catalog.pg_attribute AS a ON a.attrelid = d.adrelid
                                      AND a.attnum = d.adnum
JOIN pg_catalog.pg_class AS c ON c.oid = a.attrelid
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname = 'public'
  AND c.relname = 'alembic_version'
  AND a.attname = 'version_num'
ORDER BY a.attnum
"""

VERSION_CONSTRAINTS_SQL = """
SELECT con.conname, con.contype, con.conkey
FROM pg_catalog.pg_constraint AS con
JOIN pg_catalog.pg_class AS c ON c.oid = con.conrelid
JOIN pg_catalog.pg_namespace AS n ON n.oid = c.relnamespace
WHERE n.nspname = 'public'
  AND c.relname = 'alembic_version'
ORDER BY con.conname
"""

VERSION_INDEXES_SQL = """
SELECT idx.relname, ind.indisunique, ind.indisprimary,
       ind.indnatts, ind.indkey::text
FROM pg_catalog.pg_index AS ind
JOIN pg_catalog.pg_class AS tbl ON tbl.oid = ind.indrelid
JOIN pg_catalog.pg_class AS idx ON idx.oid = ind.indexrelid
JOIN pg_catalog.pg_namespace AS n ON n.oid = tbl.relnamespace
WHERE n.nspname = 'public'
  AND tbl.relname = 'alembic_version'
ORDER BY idx.relname
"""

DATABASE_URL_ENV = "ORMP_FRESH_RDS_DATABASE_URL"
EXPECTED_DATABASE_ENV = "ORMP_FRESH_RDS_EXPECTED_DATABASE"
EXPECTED_ENVIRONMENT_ENV = "ORMP_FRESH_RDS_EXPECTED_ENVIRONMENT"
EXPECTED_ENDPOINT_IDENTITY_ENV = "ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY"
EXPECTED_SERVER_IDENTITY_ENV = "ORMP_FRESH_RDS_EXPECTED_SERVER_IDENTITY"
EXPECTED_SYSTEM_IDENTIFIER_ENV = "ORMP_FRESH_RDS_EXPECTED_SYSTEM_IDENTIFIER"
APPROVED_DEPLOYMENT_IDENTITY_ENV = "ORMP_FRESH_RDS_APPROVED_DEPLOYMENT_IDENTITY"
OFFLINE_APPROVAL_ENV = "ORMP_FRESH_RDS_OFFLINE_APPROVED"

_CONCRETE_REVISION = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")


def normalize_endpoint_identity(value: str) -> str:
    """Normalize DNS endpoint names without resolving them to an IP address."""

    normalized = value.strip().lower().rstrip(".")
    if not normalized:
        raise FreshRdsConfigurationError("Endpoint identity is empty")
    try:
        return normalized.encode("idna").decode("ascii")
    except UnicodeError:
        raise FreshRdsConfigurationError("Endpoint identity is invalid") from None


def _normalize_server_address(value: str) -> str:
    """Normalize a PostgreSQL IP or CIDR address without DNS resolution."""

    if not isinstance(value, str) or not value.strip():
        raise FreshRdsConfigurationError("Connected server identity is unavailable")
    try:
        return str(ipaddress.ip_interface(value.strip()).ip)
    except ValueError:
        try:
            return str(ipaddress.ip_address(value.strip()))
        except ValueError:
            raise FreshRdsConfigurationError(
                "Connected server identity is invalid"
            ) from None


def _parse_server_identity(value: str) -> tuple[str, int]:
    """Parse an approved IP[:port] identity, accepting bracketed IPv6."""

    if not isinstance(value, str) or not value.strip():
        raise FreshRdsConfigurationError("Expected server identity is unavailable")
    candidate = value.strip()
    if candidate.startswith("["):
        closing = candidate.find("]")
        if closing < 0 or closing + 1 >= len(candidate) or candidate[closing + 1] != ":":
            raise FreshRdsConfigurationError("Expected server identity is invalid")
        address = candidate[1:closing]
        port_text = candidate[closing + 2:]
    else:
        if ":" not in candidate:
            raise FreshRdsConfigurationError("Expected server identity is invalid")
        address, port_text = candidate.rsplit(":", 1)
    if not port_text.isdigit():
        raise FreshRdsConfigurationError("Expected server identity is invalid")
    port = int(port_text)
    if not 1 <= port <= 65535:
        raise FreshRdsConfigurationError("Expected server identity is invalid")
    return _normalize_server_address(address), port


class FreshRdsConfigurationError(RuntimeError):
    """Raised for missing, unexpected, or ambiguous migration configuration."""


class FreshRdsTarget(NamedTuple):
    """Immutable target configuration compatible with Alembic's loader."""

    database_url: str
    expected_database: str
    expected_environment: str
    expected_endpoint_identity: str
    expected_server_identity: str
    expected_system_identifier: str
    approved_deployment_identity: str


class VersionRows(list[str]):
    """Version rows plus explicit knowledge of whether the table exists."""

    def __init__(self, values: Sequence[str], *, version_table_exists: bool):
        super().__init__(values)
        self.version_table_exists = version_table_exists


def _required_value(environ: Mapping[str, str], name: str) -> str:
    value = environ.get(name, "").strip()
    if not value:
        raise FreshRdsConfigurationError(
            f"Required fresh-RDS setting is missing: {name}"
        )
    return value


def load_target_configuration(
    environ: Mapping[str, str] | None = None,
) -> FreshRdsTarget:
    """Load explicit target settings without logging or exposing their values."""

    source = os.environ if environ is None else environ
    database_url = _required_value(source, DATABASE_URL_ENV)
    expected_database = _required_value(source, EXPECTED_DATABASE_ENV)
    expected_environment = _required_value(source, EXPECTED_ENVIRONMENT_ENV)
    expected_endpoint_identity = _required_value(
        source, EXPECTED_ENDPOINT_IDENTITY_ENV
    )
    expected_server_identity = _required_value(source, EXPECTED_SERVER_IDENTITY_ENV)
    expected_system_identifier = _required_value(
        source, EXPECTED_SYSTEM_IDENTIFIER_ENV
    )
    approved_deployment_identity = _required_value(
        source, APPROVED_DEPLOYMENT_IDENTITY_ENV
    )

    try:
        parsed_url = make_url(database_url)
    except Exception as exc:
        raise FreshRdsConfigurationError(
            "Fresh-RDS database URL is invalid"
        ) from None

    if not parsed_url.drivername.lower().startswith("postgresql"):
        raise FreshRdsConfigurationError(
            "Fresh-RDS target must use a PostgreSQL SQLAlchemy driver"
        )
    if not parsed_url.host:
        raise FreshRdsConfigurationError("Fresh-RDS target must include a host")
    if normalize_endpoint_identity(parsed_url.host) != normalize_endpoint_identity(
        expected_endpoint_identity
    ):
        raise FreshRdsConfigurationError(
            "Configured database target does not match approved endpoint identity"
        )

    return FreshRdsTarget(
        database_url=database_url,
        expected_database=expected_database,
        expected_environment=expected_environment,
        expected_endpoint_identity=expected_endpoint_identity,
        expected_server_identity=expected_server_identity,
        expected_system_identifier=expected_system_identifier,
        approved_deployment_identity=approved_deployment_identity,
    )


def validate_script_directory(path: Path = SCRIPT_DIRECTORY) -> None:
    """Reject any script directory other than this isolated directory."""

    expected = SCRIPT_DIRECTORY.resolve()
    actual = Path(path).resolve()
    if actual != expected:
        raise FreshRdsConfigurationError("Unexpected fresh-RDS script directory")


def validate_revision_target(
    target: str,
    known_revision_ids: Sequence[str] | None = None,
) -> None:
    """Require one known concrete revision, never a symbolic target."""

    value = target.strip()
    if value in {"head", "heads", "base", "current"}:
        raise FreshRdsConfigurationError("Generic Alembic targets are not permitted")
    if "@" in value or ":" in value or "," in value:
        raise FreshRdsConfigurationError("Branch or range targets are not permitted")
    if not _CONCRETE_REVISION.fullmatch(value):
        raise FreshRdsConfigurationError("Migration target is not a concrete revision")
    if known_revision_ids is not None and value not in set(known_revision_ids):
        raise FreshRdsConfigurationError("Migration target is not in the fresh-RDS lineage")


def validate_baseline_revision(
    down_revision: str | Sequence[str] | None,
    branch_labels: str | Sequence[str] | None,
) -> None:
    """Validate the required shape of the future F0 baseline revision."""

    if down_revision is not None:
        raise FreshRdsConfigurationError("Fresh-RDS baseline must have no parent revision")

    labels = {branch_labels} if isinstance(branch_labels, str) else set(branch_labels or ())
    if labels != {FRESH_BRANCH_LABEL}:
        raise FreshRdsConfigurationError(
            "Fresh-RDS baseline must carry only the fresh_rds branch label"
        )


def validate_single_fresh_head(script: ScriptDirectory) -> str:
    """Require one head and validate the complete root ancestry."""

    heads = script.get_heads()
    if len(heads) != 1:
        raise FreshRdsConfigurationError("Fresh-RDS lineage must contain exactly one head")

    head = script.get_revision(heads[0])
    if head is None:
        raise FreshRdsConfigurationError("Fresh-RDS head revision is missing")

    bases = script.get_bases()
    if len(bases) != 1:
        raise FreshRdsConfigurationError("Fresh-RDS lineage must contain exactly one root")
    baseline = script.get_revision(bases[0])
    if baseline is None:
        raise FreshRdsConfigurationError("Fresh-RDS baseline revision is missing")
    validate_baseline_revision(baseline.down_revision, baseline.branch_labels)

    ancestry = list(script.walk_revisions(head=head.revision, base="base"))
    ancestry_ids = {revision.revision for revision in ancestry}
    all_revisions = _all_script_revisions(script)
    all_ids = {revision.revision for revision in all_revisions}
    if all_ids != ancestry_ids:
        raise FreshRdsConfigurationError(
            "Fresh-RDS lineage contains disconnected or unexpected revisions"
        )
    if LEGACY_REVISION in ancestry_ids:
        raise FreshRdsConfigurationError("Legacy revision ancestry is not permitted")
    return head.revision


def _all_script_revisions(script: ScriptDirectory) -> list[Any]:
    """Return every loaded revision using Alembic's public traversal API.

    Traversing from every public head is important: a disconnected component
    has its own head and is therefore included, while no private
    ``revision_map`` storage is required.
    """

    try:
        heads = tuple(script.get_heads())
    except Exception:
        raise FreshRdsConfigurationError("Fresh-RDS revision heads are unavailable") from None
    if not heads:
        raise FreshRdsConfigurationError("Fresh-RDS revision heads are unavailable")
    revisions: list[Any] = []
    seen: set[str] = set()
    for head in heads:
        try:
            values = script.walk_revisions(head=head, base="base")
            for value in values:
                revision = getattr(value, "revision", None)
                if revision and revision not in seen:
                    seen.add(revision)
                    revisions.append(value)
        except Exception:
            raise FreshRdsConfigurationError(
                "Fresh-RDS revision traversal is unavailable"
            ) from None
    return revisions


def validate_version_rows(
    version_rows: Sequence[str],
    known_revision_ids: Sequence[str],
    fresh_revision_ids: Sequence[str],
    *,
    migration_mode: str,
    database_verified_empty: bool,
    expected_predecessor: str | None,
) -> None:
    """Validate version state against an explicitly authorized release mode."""

    if len(version_rows) > 1:
        raise FreshRdsConfigurationError("Multiple Alembic version rows are not permitted")
    if migration_mode == "initial":
        if expected_predecessor is not None:
            raise FreshRdsConfigurationError("Initial F0 cannot specify a predecessor")
        if version_rows or not database_verified_empty:
            raise FreshRdsConfigurationError(
                "Initial F0 requires explicitly verified empty version state"
            )
        return
    if migration_mode != "incremental":
        raise FreshRdsConfigurationError("Migration mode is not approved")
    if not expected_predecessor:
        raise FreshRdsConfigurationError("Incremental migration predecessor is missing")
    if not version_rows:
        raise FreshRdsConfigurationError("Incremental migration predecessor is absent")

    current = version_rows[0]
    if current == LEGACY_REVISION:
        raise FreshRdsConfigurationError("Legacy Alembic revision found on fresh-RDS target")
    if current not in set(known_revision_ids):
        raise FreshRdsConfigurationError("Unknown Alembic revision found on target")
    if current not in set(fresh_revision_ids):
        raise FreshRdsConfigurationError("Alembic revision is outside the fresh-RDS lineage")
    if current != expected_predecessor:
        raise FreshRdsConfigurationError("Unexpected Alembic predecessor for this release")


def validate_predecessor_authorization(
    attributes: Mapping[str, Any],
    known_revision_ids: Sequence[str],
) -> tuple[str, str | None]:
    """Require explicit initial-empty or concrete incremental authorization."""

    mode = attributes.get("fresh_rds_migration_mode")
    predecessor = attributes.get("fresh_rds_expected_predecessor")
    if mode == "initial":
        if attributes.get("fresh_rds_initial_empty_approved") is not True:
            raise FreshRdsConfigurationError(
                "Initial F0 empty-state approval is missing"
            )
        if predecessor is not None:
            raise FreshRdsConfigurationError("Initial F0 cannot include a predecessor")
        return mode, None
    if mode != "incremental" or not isinstance(predecessor, str):
        raise FreshRdsConfigurationError(
            "Incremental migrations require an explicit predecessor revision"
        )
    validate_revision_target(predecessor, known_revision_ids)
    return mode, predecessor


def verify_deployment_identity(
    target: FreshRdsTarget,
    observed_deployment_identity: str | None,
) -> None:
    """Compare an independently supplied deployment attestation to approval."""

    if not observed_deployment_identity:
        raise FreshRdsConfigurationError("Deployment identity attestation is missing")
    if observed_deployment_identity != target.approved_deployment_identity:
        raise FreshRdsConfigurationError("Deployment identity is not approved")


def verify_environment_identity(
    target: FreshRdsTarget,
    observed_environment: str | None,
) -> None:
    """Require the runner's selected environment to match approval."""

    if not observed_environment:
        raise FreshRdsConfigurationError("Migration environment identity is missing")
    if observed_environment != target.expected_environment:
        raise FreshRdsConfigurationError("Migration environment identity is unexpected")


def verify_endpoint_identity(
    target: FreshRdsTarget,
    observed_endpoint_identity: str | None,
) -> None:
    """Verify endpoint identity from an independent runner-side source.

    This value is intentionally not compared with inet_server_addr(), which is
    a connected server address and may differ from a managed RDS endpoint.
    """

    if not observed_endpoint_identity:
        raise FreshRdsConfigurationError("Endpoint identity attestation is missing")
    if observed_endpoint_identity != target.expected_endpoint_identity:
        raise FreshRdsConfigurationError("Endpoint identity is unexpected")


def verify_runtime_database_identity(connection: Any, target: FreshRdsTarget) -> None:
    """Verify DB identity before metadata/version queries.

    ``inet_server_addr()`` and ``inet_server_port()`` identify the connected
    server address, not the managed endpoint hostname. ``system_identifier``
    identifies the PostgreSQL cluster, not endpoint or primary/replica role.
    ``pg_control_system()`` may be unavailable to a restricted RDS role; that
    permission failure is deliberately fatal unless a future approved runner
    supplies a different verified cluster-identity mechanism.
    """

    try:
        row = connection.execute(
            text(
                "SELECT current_database(), inet_server_addr()::text, "
                "inet_server_port(), current_setting('cluster_name', true), "
                "(SELECT system_identifier::text FROM pg_control_system())"
            )
        ).one()
    except Exception:
        raise FreshRdsConfigurationError(
            "PostgreSQL runtime identity could not be verified"
        ) from None
    current_database, server_address, server_port, _cluster_name, system_identifier = row
    if current_database != target.expected_database:
        raise FreshRdsConfigurationError("Connected database identity is unexpected")
    if server_address is None or server_port is None:
        raise FreshRdsConfigurationError("Connected server identity is unavailable")
    try:
        expected_server = _parse_server_identity(target.expected_server_identity)
        observed_server = (_normalize_server_address(server_address), int(server_port))
    except (FreshRdsConfigurationError, TypeError, ValueError):
        raise FreshRdsConfigurationError("Connected server identity is invalid") from None
    if not 1 <= observed_server[1] <= 65535:
        raise FreshRdsConfigurationError("Connected server identity is invalid")
    if observed_server != expected_server:
        raise FreshRdsConfigurationError("Connected server identity is unexpected")
    if not system_identifier or system_identifier != target.expected_system_identifier:
        raise FreshRdsConfigurationError("PostgreSQL system identity is unavailable")


def _revision_ids(script: ScriptDirectory) -> tuple[list[str], list[str]]:
    approved_head = validate_single_fresh_head(script)
    revisions = _all_script_revisions(script)
    known = [revision.revision for revision in revisions]
    fresh = [revision.revision for revision in script.walk_revisions(head=approved_head, base="base")]
    return known, fresh


def _script_directory() -> ScriptDirectory:
    validate_script_directory()
    script = ScriptDirectory(str(SCRIPT_DIRECTORY))
    validate_single_fresh_head(script)
    return script


def _migration_attributes() -> Mapping[str, Any]:
    config = context.config
    attributes = getattr(config, "attributes", None)
    if not isinstance(attributes, Mapping):
        raise FreshRdsConfigurationError("Fresh-RDS runner attributes are missing")
    return attributes


def _require_runner_target(
    script: ScriptDirectory,
) -> tuple[FreshRdsTarget, str, Mapping[str, Any], str, str | None]:
    target = load_target_configuration()
    attributes = _migration_attributes()
    verify_environment_identity(target, attributes.get("fresh_rds_environment"))
    verify_endpoint_identity(target, attributes.get("fresh_rds_endpoint_identity"))
    observed_identity = attributes.get("fresh_rds_deployment_identity")
    verify_deployment_identity(target, observed_identity)
    requested_revision = attributes.get("fresh_rds_target_revision")
    if not isinstance(requested_revision, str):
        raise FreshRdsConfigurationError("Concrete fresh-RDS target revision is missing")
    known, _fresh = _revision_ids(script)
    validate_revision_target(requested_revision, known)
    if requested_revision != validate_single_fresh_head(script):
        raise FreshRdsConfigurationError("Target revision is not the reviewed fresh-RDS head")
    migration_mode, expected_predecessor = validate_predecessor_authorization(
        attributes, known
    )
    return target, requested_revision, attributes, migration_mode, expected_predecessor


def _fresh_upgrade_steps(
    script: ScriptDirectory,
    requested_revision: str,
    current_heads: Sequence[str] | tuple[str, ...],
    _migration_context: Any,
) -> list[Any]:
    """Return the concrete fresh-RDS upgrade steps for Alembic's callback."""

    return script._upgrade_revs(requested_revision, current_heads)


def _verify_applied_revision(connection: Any, expected_revision: str) -> None:
    """Fail closed unless the authorized target revision was actually recorded."""

    try:
        rows = connection.execute(
            text('SELECT version_num FROM "public"."alembic_version" ORDER BY version_num')
        ).fetchall()
    except Exception:
        raise FreshRdsConfigurationError(
            "Fresh-RDS migration did not produce a verifiable version table"
        ) from None
    if [str(row[0]) for row in rows] != [expected_revision]:
        raise FreshRdsConfigurationError(
            "Fresh-RDS migration did not apply the authorized target revision"
        )


def _catalog_inventory(connection: Any) -> dict[str, list[tuple[Any, ...]]]:
    """Inspect all supported persistent object classes, failing closed."""

    queries = (
        ("schemas", CATALOG_SCHEMAS_SQL),
        ("relations", CATALOG_OBJECTS_SQL),
        ("routines", CATALOG_ROUTINES_SQL),
        ("types", CATALOG_TYPES_SQL),
        ("extensions", CATALOG_EXTENSIONS_SQL),
        ("operators", CATALOG_OPERATORS_SQL),
        ("operator classes", CATALOG_OPERATOR_CLASSES_SQL),
        ("operator families", CATALOG_OPERATOR_FAMILIES_SQL),
        ("casts", CATALOG_CASTS_SQL),
        ("conversions", CATALOG_CONVERSIONS_SQL),
        ("foreign-data wrappers", CATALOG_FOREIGN_WRAPPERS_SQL),
        ("languages", CATALOG_LANGUAGES_SQL),
        ("text-search configurations", CATALOG_TEXT_SEARCH_CONFIGS_SQL),
        ("text-search dictionaries", CATALOG_TEXT_SEARCH_DICTIONARIES_SQL),
        ("text-search parsers", CATALOG_TEXT_SEARCH_PARSERS_SQL),
        ("text-search templates", CATALOG_TEXT_SEARCH_TEMPLATES_SQL),
        ("subscriptions", CATALOG_SUBSCRIPTIONS_SQL),
        ("extended statistics", CATALOG_STATISTICS_SQL),
        ("default privileges", CATALOG_DEFAULT_PRIVILEGES_SQL),
        ("replication origins", CATALOG_REPLICATION_ORIGINS_SQL),
        ("transforms", CATALOG_TRANSFORMS_SQL),
        ("collations", CATALOG_COLLATIONS_SQL),
        ("event triggers", CATALOG_EVENT_TRIGGERS_SQL),
        ("foreign servers", CATALOG_FOREIGN_SERVERS_SQL),
        ("publications", CATALOG_PUBLICATIONS_SQL),
        ("triggers", CATALOG_TRIGGERS_SQL),
        ("rules", CATALOG_RULES_SQL),
        ("policies", CATALOG_POLICIES_SQL),
        ("version columns", VERSION_COLUMNS_SQL),
        ("version defaults", VERSION_DEFAULTS_SQL),
        ("version constraints", VERSION_CONSTRAINTS_SQL),
        ("version indexes", VERSION_INDEXES_SQL),
    )
    inventory: dict[str, list[tuple[Any, ...]]] = {}
    for label, query in queries:
        try:
            inventory[label] = [tuple(row) for row in connection.execute(text(query)).fetchall()]
        except Exception:
            raise FreshRdsConfigurationError(
                f"PostgreSQL {label} catalog inspection failed"
            ) from None

    schemas = inventory["schemas"]
    if not schemas or any(not bool(row[1]) for row in schemas):
        raise FreshRdsConfigurationError(
            "PostgreSQL catalog schema visibility is incomplete"
        )
    if {str(row[0]) for row in schemas} != {VERSION_SCHEMA}:
        raise FreshRdsConfigurationError("Unexpected custom PostgreSQL schema exists")
    return inventory


def _normalize_attnums(value: Any) -> tuple[int, ...]:
    if isinstance(value, (list, tuple)):
        return tuple(int(item) for item in value)
    if isinstance(value, str):
        return tuple(int(item) for item in value.strip("{}").split(",") if item)
    return ()


def validate_type_inventory(
    type_rows: Sequence[tuple[Any, ...]],
    version_relation_oids: set[Any],
) -> list[tuple[Any, ...]]:
    """Return types not explained by an approved version table.

    PostgreSQL automatically creates a composite row type for a table and an
    array type for that composite. Those two implicit types are the only
    non-system types permitted here. Enums, domains, custom base, range,
    multirange, pseudo, and unrelated composite types are rejected.
    """

    implicit_composites = {
        row[1] for row in type_rows
        if row[3] == "c" and row[4] in version_relation_oids
    }
    unexpected = []
    for row in type_rows:
        typtype = row[3]
        typrelid = row[4]
        typelem = row[5]
        if typtype == "c" and typrelid in version_relation_oids:
            continue
        if typtype == "b" and typelem in implicit_composites:
            continue
        unexpected.append(row)
    return unexpected


def validate_version_table_structure(
    inventory: Mapping[str, Sequence[tuple[Any, ...]]],
) -> None:
    """Require Alembic 1.20's standard public version-table structure."""

    columns = list(inventory.get("version columns", ()))
    if columns != [("version_num", "character varying(32)", True, 1, "", "")]:
        raise FreshRdsConfigurationError("Alembic version table columns are unexpected")
    if inventory.get("version defaults"):
        raise FreshRdsConfigurationError("Alembic version table defaults are unexpected")

    constraints = list(inventory.get("version constraints", ()))
    if len(constraints) != 1:
        raise FreshRdsConfigurationError("Alembic version table constraints are unexpected")
    conname, contype, conkey = constraints[0]
    if conname != "alembic_version_pkc" or contype != "p" or _normalize_attnums(conkey) != (1,):
        raise FreshRdsConfigurationError("Alembic version table primary key is unexpected")

    indexes = list(inventory.get("version indexes", ()))
    if len(indexes) != 1:
        raise FreshRdsConfigurationError("Alembic version table indexes are unexpected")
    index_name, is_unique, is_primary, number_of_columns, index_key = indexes[0]
    if (
        index_name != "alembic_version_pkc"
        or not is_unique
        or not is_primary
        or number_of_columns != 1
        or _normalize_attnums(index_key) != (1,)
    ):
        raise FreshRdsConfigurationError("Alembic version table uniqueness is unexpected")

    if inventory.get("triggers"):
        raise FreshRdsConfigurationError("Alembic version table has unexpected triggers")
    if inventory.get("rules"):
        raise FreshRdsConfigurationError("Alembic version table has unexpected rules")
    if inventory.get("policies"):
        raise FreshRdsConfigurationError("Alembic version table has unexpected row policies")


def _version_rows(connection: Any) -> tuple[VersionRows, bool]:
    """Return version rows and proven-empty state from PostgreSQL catalogs."""

    inventory = _catalog_inventory(connection)
    objects = inventory["relations"]
    named_version_objects = [row for row in objects if row[1] == VERSION_TABLE]
    if len(named_version_objects) > 1:
        raise FreshRdsConfigurationError(
            "Multiple user-schema alembic_version tables are not permitted"
        )
    if named_version_objects:
        version_object = named_version_objects[0]
        if (
            version_object[0] != VERSION_SCHEMA
            or version_object[2] != "r"
            or len(version_object) < 7
            or version_object[4] != "p"
        ):
            raise FreshRdsConfigurationError(
                "Alembic version table relation properties are unexpected"
            )
    version_objects = [row for row in named_version_objects if row[0] == VERSION_SCHEMA]
    unexpected_relations = [
        row for row in objects
        if not (row[0] == VERSION_SCHEMA and row[1] == VERSION_TABLE and row[2] in {"r", "p"})
    ]
    if unexpected_relations:
        return VersionRows([], version_table_exists=bool(version_objects)), False
    version_relation_oids = {row[3] for row in version_objects}
    if any(bool(row[5]) or bool(row[6]) for row in version_objects):
        raise FreshRdsConfigurationError("Alembic version table row security is unexpected")
    unexpected_objects = {
        "routines": inventory["routines"],
        "extensions": [
            row for row in inventory["extensions"]
            if (str(row[0]), str(row[1])) not in ALLOWED_EXTENSIONS
        ],
        "collations": inventory["collations"],
        "event triggers": inventory["event triggers"],
        "foreign servers": inventory["foreign servers"],
        "publications": inventory["publications"],
        "operators": inventory["operators"],
        "operator classes": inventory["operator classes"],
        "operator families": inventory["operator families"],
        "casts": inventory["casts"],
        "conversions": inventory["conversions"],
        "foreign-data wrappers": inventory["foreign-data wrappers"],
        "languages": [
            row for row in inventory["languages"]
            if str(row[0]) not in ALLOWED_PROCEDURAL_LANGUAGES
        ],
        "text-search configurations": inventory["text-search configurations"],
        "text-search dictionaries": inventory["text-search dictionaries"],
        "text-search parsers": inventory["text-search parsers"],
        "text-search templates": inventory["text-search templates"],
        "subscriptions": inventory["subscriptions"],
        "extended statistics": inventory["extended statistics"],
        "default privileges": inventory["default privileges"],
        "replication origins": inventory["replication origins"],
        "transforms": inventory["transforms"],
    }
    if any(unexpected_objects.values()):
        return VersionRows([], version_table_exists=bool(version_objects)), False
    triggers = inventory["triggers"]
    if any(row[0] == VERSION_SCHEMA and row[1] == VERSION_TABLE for row in triggers):
        raise FreshRdsConfigurationError("Alembic version table has unexpected triggers")
    if any(not bool(row[3]) for row in triggers):
        return VersionRows([], version_table_exists=bool(version_objects)), False
    rules = inventory["rules"]
    if any(row[0] == VERSION_SCHEMA and row[1] == VERSION_TABLE for row in rules):
        raise FreshRdsConfigurationError("Alembic version table has unexpected rules")
    if rules:
        return VersionRows([], version_table_exists=bool(version_objects)), False
    policies = inventory["policies"]
    if any(row[0] == VERSION_SCHEMA and row[1] == VERSION_TABLE for row in policies):
        raise FreshRdsConfigurationError("Alembic version table has unexpected row policies")
    if policies:
        return VersionRows([], version_table_exists=bool(version_objects)), False
    unexpected_types = validate_type_inventory(inventory["types"], version_relation_oids)
    if unexpected_types:
        return VersionRows([], version_table_exists=bool(version_objects)), False
    if not version_objects:
        return VersionRows([], version_table_exists=False), True
    validate_version_table_structure(inventory)
    try:
        rows = connection.execute(
            text('SELECT version_num FROM "public"."alembic_version" ORDER BY version_num')
        ).fetchall()
    except Exception:
        raise FreshRdsConfigurationError(
            "Alembic version table could not be inspected"
        ) from None
    return VersionRows(
        [str(row[0]) for row in rows],
        version_table_exists=True,
    ), not rows


def validate_offline_approval(
    environ: Mapping[str, str], attributes: Mapping[str, Any]
) -> None:
    """Require explicit human/runner approval before offline SQL generation."""

    if environ.get(OFFLINE_APPROVAL_ENV) != "1":
        raise FreshRdsConfigurationError("Offline mode requires explicit runner approval")
    if not attributes.get("fresh_rds_offline_identity_reviewed"):
        raise FreshRdsConfigurationError("Offline identity review is missing")


def run_migrations_offline() -> None:
    """Generate SQL only when the explicit future runner opts into offline mode."""

    target = load_target_configuration()
    script = _script_directory()
    _target, requested_revision, attributes, _mode, _predecessor = _require_runner_target(script)
    validate_offline_approval(os.environ, attributes)

    context.configure(
        url=target.database_url,
        target_metadata=None,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        script=script,
        destination_rev=requested_revision,
        version_table=VERSION_TABLE,
        version_table_schema=VERSION_SCHEMA,
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run only an explicitly authorized fresh-RDS target."""

    target = load_target_configuration()
    script = _script_directory()
    _target, requested_revision, attributes, migration_mode, expected_predecessor = _require_runner_target(script)
    try:
        engine = create_engine(target.database_url, poolclass=pool.NullPool)
    except Exception:
        raise FreshRdsConfigurationError("Fresh-RDS database engine could not be configured") from None
    try:
        with engine.connect() as connection:
            verify_runtime_database_identity(connection, target)
            rows, database_verified_empty = _version_rows(connection)
            known, fresh = _revision_ids(script)
            validate_version_rows(
                rows,
                known,
                fresh,
                migration_mode=migration_mode,
                database_verified_empty=database_verified_empty,
                expected_predecessor=expected_predecessor,
            )
            # Identity and catalog inspection may have opened SQLAlchemy's
            # implicit validation transaction. End it before Alembic takes
            # ownership of the migration transaction.
            connection.rollback()
            context.configure(
                connection=connection,
                target_metadata=None,
                version_table=VERSION_TABLE,
                version_table_schema=VERSION_SCHEMA,
                script=script,
                destination_rev=requested_revision,
                fn=lambda current_heads, migration_context: _fresh_upgrade_steps(
                    script,
                    requested_revision,
                    current_heads,
                    migration_context,
                ),
            )
            with context.begin_transaction():
                context.run_migrations()
            # Verify the committed database state, not the transaction that
            # just completed above.
            _verify_applied_revision(connection, requested_revision)
    except FreshRdsConfigurationError:
        raise
    except Exception:
        raise FreshRdsConfigurationError("Fresh-RDS migration execution failed") from None
    finally:
        engine.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
