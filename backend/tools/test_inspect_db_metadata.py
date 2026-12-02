"""Mock-only tests for the standalone database metadata inspector."""

from __future__ import annotations

import ast
import json
from pathlib import Path
from unittest.mock import Mock

import pytest

from backend.tools import inspect_db_metadata as inspector


class FakeCursor:
    def __init__(
        self,
        *,
        database: str = "ormp",
        system_identifier: str = "sid-1",
        role_rows=None,
        theme_rows=None,
    ):
        self.database = database
        self.system_identifier = system_identifier
        self.role_rows = role_rows or [("Engineer", 1), ("Unexpected Role", 3)]
        self.theme_rows = theme_rows or [("default", 2), ("unexpected-theme", 4)]
        self.executed: list[str] = []
        self.last_sql = ""

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback):
        return False

    def execute(self, sql, params=()):
        del params
        self.last_sql = sql
        self.executed.append(sql)

    def fetchone(self):
        normalized = " ".join(self.last_sql.split())
        if "current_database()" in normalized:
            return (self.database, "127.0.0.1")
        if "pg_control_system" in normalized:
            return (self.system_identifier,)
        if "to_regclass" in normalized:
            return (False,)
        if "FILTER (WHERE username" in normalized:
            return (0, 1, 0)
        if 'count(*) FROM "public"."users"' in normalized:
            return (1,)
        return (0,)

    def fetchall(self):
        normalized = " ".join(self.last_sql.split())
        if "information_schema.columns" in normalized:
            return [
                ("users", "user_id", "uuid", "uuid", None, "NO", None),
                ("users", "username", "character varying", "varchar", 100, "YES", None),
                ("users", "role", "character varying", "varchar", 50, "NO", None),
                ("users", "company_id", "uuid", "uuid", None, "YES", None),
                (
                    "company_theme_settings",
                    "theme_key",
                    "character varying",
                    "varchar",
                    50,
                    "NO",
                    None,
                ),
            ]
        if "GROUP BY role" in normalized:
            return self.role_rows
        if "GROUP BY theme_key" in normalized:
            return self.theme_rows
        return []


class FakeConnection:
    def __init__(self, cursor: FakeCursor):
        self.fake_cursor = cursor
        self.rollback_called = False
        self.close_called = False

    def cursor(self):
        return self.fake_cursor

    def rollback(self):
        self.rollback_called = True

    def close(self):
        self.close_called = True


@pytest.fixture(autouse=True)
def no_real_connection(monkeypatch):
    def forbidden_connect(*args, **kwargs):
        raise AssertionError("real database connection attempted")

    monkeypatch.setattr(inspector.psycopg, "connect", forbidden_connect)


def config(**overrides):
    values = {
        "database_url": "postgresql://user:secret@example.invalid/db",
        "expected_database": "ormp",
        "expected_server_identity": "sid-1",
        "server_identity_kind": "system_identifier",
        "expected_system_identifier": "sid-1",
        "expected_cluster_name": None,
        "expected_server_address": None,
        "connect_timeout": 7,
    }
    values.update(overrides)
    return inspector.InspectorConfig(**values)


def set_required_environment(monkeypatch):
    monkeypatch.setenv(inspector.DATABASE_URL_ENV, "postgresql://user:secret@example.invalid/db")
    monkeypatch.setenv(inspector.EXPECTED_DATABASE_ENV, "ormp")
    monkeypatch.setenv(inspector.EXPECTED_SERVER_IDENTITY_ENV, "sid-1")
    monkeypatch.setenv(inspector.SERVER_IDENTITY_KIND_ENV, "system_identifier")
    monkeypatch.setenv(inspector.CONNECT_TIMEOUT_ENV, "7")


def test_missing_connection_url(monkeypatch):
    monkeypatch.delenv(inspector.DATABASE_URL_ENV, raising=False)
    with pytest.raises(inspector.InspectorError, match="DATABASE_URL"):
        inspector.load_config()


def test_missing_expected_database_identity(monkeypatch):
    set_required_environment(monkeypatch)
    monkeypatch.delenv(inspector.EXPECTED_DATABASE_ENV)
    with pytest.raises(inspector.InspectorError, match="EXPECTED_DATABASE"):
        inspector.load_config()


def test_database_identity_mismatch_stops_before_metadata(monkeypatch):
    cursor = FakeCursor(database="unexpected")
    connection = FakeConnection(cursor)
    monkeypatch.setattr(inspector.psycopg, "connect", Mock(return_value=connection))

    with pytest.raises(inspector.InspectorError, match="database"):
        inspector.inspect_database(config())

    assert cursor.executed[:3] == [
        "BEGIN READ ONLY",
        "SET LOCAL statement_timeout = '15s'",
        "SET LOCAL lock_timeout = '2s'",
    ]
    assert not any("information_schema" in sql for sql in cursor.executed)
    assert connection.rollback_called
    assert connection.close_called


def test_server_identity_mismatch_stops_before_metadata(monkeypatch):
    cursor = FakeCursor(system_identifier="unexpected")
    connection = FakeConnection(cursor)
    monkeypatch.setattr(inspector.psycopg, "connect", Mock(return_value=connection))

    with pytest.raises(inspector.InspectorError, match="system identity"):
        inspector.inspect_database(config())

    assert not any("information_schema" in sql for sql in cursor.executed)
    assert connection.rollback_called
    assert connection.close_called


def test_optional_endpoint_identity_is_verified(monkeypatch):
    cursor = FakeCursor()
    connection = FakeConnection(cursor)
    monkeypatch.setattr(inspector.psycopg, "connect", Mock(return_value=connection))

    with pytest.raises(inspector.InspectorError, match="approved endpoint"):
        inspector.inspect_database(config(expected_server_address="10.0.0.9"))

    assert not any("information_schema" in sql for sql in cursor.executed)
    assert connection.rollback_called
    assert connection.close_called


def test_read_only_is_first_and_identity_precedes_metadata(monkeypatch):
    cursor = FakeCursor()
    connection = FakeConnection(cursor)
    connect = Mock(return_value=connection)
    monkeypatch.setattr(inspector.psycopg, "connect", connect)

    report = inspector.inspect_database(config())

    assert cursor.executed[0] == "BEGIN READ ONLY"
    identity_index = next(i for i, sql in enumerate(cursor.executed) if "pg_control_system" in sql)
    metadata_index = next(
        i for i, sql in enumerate(cursor.executed) if "information_schema.columns" in sql
    )
    assert identity_index < metadata_index
    connect.assert_called_once_with(config().database_url, connect_timeout=7)
    assert connection.rollback_called
    assert connection.close_called
    assert report["target"]["credentials_logged"] is False


def test_rollback_and_close_on_query_failure(monkeypatch):
    cursor = FakeCursor()
    cursor.execute = Mock(side_effect=RuntimeError("postgresql://secret@host/db"))
    connection = FakeConnection(cursor)
    monkeypatch.setattr(inspector.psycopg, "connect", Mock(return_value=connection))

    with pytest.raises(inspector.InspectorError) as error:
        inspector.inspect_database(config())

    assert "postgresql://secret@host/db" not in str(error.value)
    assert connection.rollback_called
    assert connection.close_called


def test_driver_exception_and_url_are_not_printed(monkeypatch, capsys):
    secret_url = "postgresql://secret:password@host.example/db"
    monkeypatch.setenv(inspector.DATABASE_URL_ENV, secret_url)
    set_required_environment(monkeypatch)
    monkeypatch.setattr(
        inspector.psycopg,
        "connect",
        Mock(side_effect=RuntimeError(secret_url)),
    )

    assert inspector.main() == 2
    output = capsys.readouterr()
    assert secret_url not in output.out
    assert secret_url not in output.err
    assert "database connection failed" in output.err


@pytest.mark.parametrize(
    "expression",
    [
        "CHECK (status = 'secret-value')",
        "CHECK (amount > 12345 AND ratio = 1.25)",
        "CHECK (note = 'embedded '' quote')",
        "CHECK (token = 'AWS_SECRET_PLACEHOLDER')",
        "CHECK (payload = $$secret-dollar-value$$)",
    ],
)
def test_sql_expression_redaction(expression):
    redacted = inspector._redact_sql_expression(expression)
    assert redacted is not None
    assert "secret" not in redacted.lower()
    assert "12345" not in redacted
    assert "1.25" not in redacted
    assert "AWS_SECRET_PLACEHOLDER" not in redacted
    assert "<string>" in redacted or "<number>" in redacted


def test_aggregate_identifiers_are_fixed_and_allowlisted():
    assert set(inspector.AGGREGATE_TABLE_SQL) == set(inspector.RELEVANT_TABLES)
    for table in inspector.RELEVANT_TABLES:
        assert inspector.AGGREGATE_TABLE_SQL[table] == inspector.quote_fixed_identifier(table)
    with pytest.raises(inspector.InspectorError):
        inspector.quote_fixed_identifier("users; DROP TABLE users")


def test_no_ddl_or_dml_in_query_allowlist():
    forbidden = ("INSERT", "UPDATE", "DELETE", "CREATE", "ALTER", "DROP", "TRUNCATE")
    assert not any(
        statement.split(maxsplit=1)[0] in forbidden
        for statement in inspector.TRANSACTION_CONTROL_SQL.values()
    )
    assert all(
        sql.lstrip().upper().startswith("SELECT ")
        for sql in inspector.QUERY_SQL.values()
    )


def test_unknown_select_query_is_rejected():
    with pytest.raises(inspector.InspectorError, match="unknown metadata query"):
        inspector._fetchone(FakeCursor(), "SELECT 1")


def test_every_registered_query_is_select_and_call_sites_use_query_ids():
    source = Path(inspector.__file__).read_text(encoding="utf-8")
    tree = ast.parse(source)
    literal_ids = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
            continue
        if node.func.id not in {"_fetchone", "_fetchall"}:
            continue
        if len(node.args) >= 2 and isinstance(node.args[1], ast.Constant):
            literal_ids.add(node.args[1].value)

    assert literal_ids <= set(inspector.QUERY_SQL)
    assert all(
        query_id.startswith("row_count:") and query_id.split(":", 1)[1] in inspector.RELEVANT_TABLES
        for query_id in inspector.QUERY_SQL
        if query_id.startswith("row_count:")
    )


def test_json_contains_approved_top_level_sections(monkeypatch):
    cursor = FakeCursor()
    connection = FakeConnection(cursor)
    monkeypatch.setattr(inspector.psycopg, "connect", Mock(return_value=connection))

    report = inspector.inspect_database(config())
    encoded = json.dumps(report)
    decoded = json.loads(encoded)

    assert set(decoded) == {
        "inspector_version",
        "target",
        "schema_metadata",
        "aggregate_counts",
    }
    assert "secret" not in encoded.lower()


def test_unrecognized_role_and_theme_values_are_counted_but_not_emitted(monkeypatch):
    cursor = FakeCursor(
        role_rows=[("Engineer", 2), ("Unapproved Role", 5)],
        theme_rows=[("default", 3), ("unapproved-theme", 7)],
    )
    connection = FakeConnection(cursor)
    monkeypatch.setattr(inspector.psycopg, "connect", Mock(return_value=connection))

    report = inspector.inspect_database(config())
    encoded = json.dumps(report)

    role_counts = report["aggregate_counts"]["users_by_role"]
    theme_counts = report["aggregate_counts"]["theme_key_counts"]
    assert role_counts["recognized"]["Engineer"] == 2
    assert role_counts["unrecognized_count"] == 5
    assert theme_counts["recognized"]["default"] == 3
    assert theme_counts["unrecognized_count"] == 7
    assert "Unapproved Role" not in encoded
    assert "unapproved-theme" not in encoded
