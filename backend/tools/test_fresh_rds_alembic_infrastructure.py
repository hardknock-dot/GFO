"""Static and isolated checks for the fresh-RDS Alembic infrastructure.

These tests do not import application code, create an engine, open a socket, or
execute Alembic. The environment module is parsed and its pure validators are
loaded with the final execution block removed.
"""

from __future__ import annotations

import ast
import configparser
import hashlib
import importlib.metadata
import sys
import types
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FRESH_DIR = ROOT / "backend" / "alembic_fresh_rds"
FRESH_ENV = FRESH_DIR / "env.py"
FRESH_INI = ROOT / "backend" / "alembic_fresh_rds.ini"
LEGACY_INI = ROOT / "alembic.ini"
LEGACY_REVISION = (
    ROOT / "backend" / "alembic" / "versions" / "0001_add_engineer_account_fields.py"
)

LEGACY_INI_SHA256 = "539DA21B129DC453573E979516CB954D662367AFCEE107B75E695540D873F54D"
LEGACY_REVISION_SHA256 = "666B95DDA8BA56F608E16FF02F54CBD21EBECAF8E8036C30BBE98DB160DB3351"


class _Rows:
    def __init__(self, rows):
        self._rows = rows

    def fetchall(self):
        return list(self._rows)

    def one(self):
        if len(self._rows) != 1:
            raise RuntimeError("expected one row")
        return self._rows[0]


class _CatalogConnection:
    def __init__(self, schemas, objects, versions=None, failure=None, extras=None, failure_on=None):
        self.schemas = schemas
        self.objects = objects
        self.versions = versions or []
        self.failure = failure
        self.extras = extras or {}
        self.failure_on = failure_on
        self.statements = []

    def execute(self, statement):
        sql = str(statement)
        self.statements.append(sql)
        if self.failure or (self.failure_on and self.failure_on in sql):
            raise self.failure or RuntimeError("catalog failure")
        normalized = " ".join(sql.split())
        # Dispatch by the query's defining FROM clause, before any generic
        # joined-catalog fragment can match a different fixture.
        query_fixtures = (
            ("FROM pg_catalog.pg_operator AS o", self.extras.get("pg_operator", [])),
            ("FROM pg_catalog.pg_opclass AS oc", self.extras.get("pg_opclass", [])),
            ("FROM pg_catalog.pg_opfamily AS ofam", self.extras.get("pg_opfamily", [])),
            ("FROM pg_catalog.pg_cast AS ca", self.extras.get("pg_cast", [])),
            ("FROM pg_catalog.pg_conversion AS c", self.extras.get("pg_conversion", [])),
            ("FROM pg_catalog.pg_foreign_data_wrapper", self.extras.get("pg_foreign_data_wrapper", [])),
            ("FROM pg_catalog.pg_language", self.extras.get("pg_language", [])),
            ("FROM pg_catalog.pg_subscription", self.extras.get("pg_subscription", [])),
            ("FROM pg_catalog.pg_statistic_ext AS s", self.extras.get("pg_statistic_ext", [])),
            ("FROM pg_catalog.pg_default_acl AS d", self.extras.get("pg_default_acl", [])),
            ("FROM pg_catalog.pg_replication_origin", self.extras.get("pg_replication_origin", [])),
            ("FROM pg_catalog.pg_transform AS t", self.extras.get("pg_transform", [])),
            ("FROM pg_catalog.pg_ts_config AS c", self.extras.get("pg_ts_config", [])),
            ("FROM pg_catalog.pg_ts_dict AS d", self.extras.get("pg_ts_dict", [])),
            ("FROM pg_catalog.pg_ts_parser AS p", self.extras.get("pg_ts_parser", [])),
            ("FROM pg_catalog.pg_ts_template AS t", self.extras.get("pg_ts_template", [])),
            ("FROM pg_catalog.pg_namespace AS n", self.schemas),
            ("FROM pg_catalog.pg_class AS c", self.objects),
            ("FROM pg_catalog.pg_proc AS p", self.extras.get("pg_proc", [])),
            ("FROM pg_catalog.pg_type AS t", self.extras.get("pg_type", [])),
            ("FROM pg_catalog.pg_extension AS e", self.extras.get("pg_extension", [])),
            ("FROM pg_catalog.pg_collation AS c", self.extras.get("pg_collation", [])),
            ("FROM pg_catalog.pg_event_trigger", self.extras.get("pg_event_trigger", [])),
            ("FROM pg_catalog.pg_foreign_server", self.extras.get("pg_foreign_server", [])),
            ("FROM pg_catalog.pg_publication", self.extras.get("pg_publication", [])),
            ("FROM pg_catalog.pg_trigger AS t", self.extras.get("pg_trigger", [])),
            ("FROM pg_catalog.pg_rewrite AS r", self.extras.get("pg_rewrite", [])),
            ("FROM pg_catalog.pg_policy AS p", self.extras.get("pg_policy", [])),
            ("FROM pg_catalog.pg_attribute AS a", self.extras.get("pg_attribute", [])),
            ("FROM pg_catalog.pg_attrdef AS d", self.extras.get("pg_attrdef", [])),
            ("FROM pg_catalog.pg_constraint AS con", self.extras.get("pg_constraint", [])),
            ("FROM pg_catalog.pg_index AS ind", self.extras.get("pg_index", [])),
        )
        for fragment, rows in query_fixtures:
            if fragment in normalized:
                return _Rows(rows)
        if normalized == 'SELECT version_num FROM "public"."alembic_version" ORDER BY version_num':
            return _Rows(self.versions)
        raise AssertionError(f"unexpected query in mock: {sql}")


class _IdentityConnection:
    def __init__(self, row=None, failure=None):
        self.row = row
        self.failure = failure
        self.statements = []

    def execute(self, statement):
        self.statements.append(str(statement))
        if self.failure:
            raise self.failure
        return _Rows([self.row])


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def _load_pure_environment_namespace() -> types.ModuleType:
    """Load only definitions; never execute Alembic's environment entrypoint."""

    tree = ast.parse(FRESH_ENV.read_text(encoding="utf-8"))
    filtered = []
    for node in tree.body:
        if isinstance(node, ast.If) and isinstance(node.test, ast.Call):
            # Remove the final context.is_offline_mode() / run_migrations block.
            if isinstance(node.test.func, ast.Attribute) and node.test.func.attr == "is_offline_mode":
                continue
        filtered.append(node)
    tree.body = filtered

    module = types.ModuleType("fresh_rds_env_static_test")
    module.__file__ = str(FRESH_ENV)
    sys.modules[module.__name__] = module
    exec(compile(tree, str(FRESH_ENV), "exec"), module.__dict__)
    return module


class FreshRdsInfrastructureTests(unittest.TestCase):
    def test_legacy_configuration_and_revision_are_unchanged(self) -> None:
        self.assertEqual(_sha256(LEGACY_INI), LEGACY_INI_SHA256)
        self.assertEqual(_sha256(LEGACY_REVISION), LEGACY_REVISION_SHA256)

    def test_fresh_configuration_points_only_to_fresh_directory(self) -> None:
        parser = configparser.RawConfigParser()
        parser.read(FRESH_INI, encoding="utf-8")
        self.assertEqual(
            parser["alembic"]["script_location"],
            "%(here)s/alembic_fresh_rds",
        )
        self.assertNotIn("sqlalchemy.url", parser["alembic"])
        self.assertNotIn("ormp_staging", FRESH_INI.read_text(encoding="utf-8"))

    def test_environment_has_no_application_or_legacy_imports(self) -> None:
        tree = ast.parse(FRESH_ENV.read_text(encoding="utf-8"))
        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.extend(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imports.append(node.module or "")
        forbidden = ("app.", "backend.app", "backend.alembic", "migrate_")
        self.assertFalse(any(name.startswith(forbidden) for name in imports), imports)

    def test_environment_has_no_create_all_call(self) -> None:
        tree = ast.parse(FRESH_ENV.read_text(encoding="utf-8"))
        calls = [
            node.func.attr
            for node in ast.walk(tree)
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
        ]
        self.assertNotIn("create_all", calls)

    def test_current_versions_directory_contains_the_linear_f0_to_f5_chain(self) -> None:
        revisions = list((FRESH_DIR / "versions").glob("*.py"))
        self.assertEqual(
            sorted(path.name for path in revisions),
            [
                "f0_core_fresh_schema.py",
                "f1_tenant_settings.py",
                "f2_operational.py",
                "f3_audit_requests.py",
                "f4_ion_upload.py",
                "f5_integrity.py",
            ],
        )

    def test_baseline_contract_is_explicit(self) -> None:
        env = _load_pure_environment_namespace()
        env.validate_baseline_revision(None, ("fresh_rds",))
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_baseline_revision("parent", ("fresh_rds",))
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_baseline_revision(None, ("legacy",))

    def test_generic_targets_are_rejected(self) -> None:
        env = _load_pure_environment_namespace()
        for target in ("head", "heads", "base", "current", "fresh_rds@head", "a:b"):
            with self.subTest(target=target):
                with self.assertRaises(env.FreshRdsConfigurationError):
                    env.validate_revision_target(target, ["f0_core"])
        env.validate_revision_target("f0_core", ["f0_core"])

    def test_legacy_and_unknown_revisions_are_rejected(self) -> None:
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_rows(
                ["0001_add_engineer_account_fields"],
                ["0001_add_engineer_account_fields"],
                [],
                migration_mode="incremental",
                database_verified_empty=False,
                expected_predecessor="0001_add_engineer_account_fields",
            )
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_rows(["unknown"], ["f0_core"], ["f0_core"], migration_mode="incremental", database_verified_empty=False, expected_predecessor="f0_core")

    def test_multiple_version_rows_and_unverified_empty_state_fail_closed(self) -> None:
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_rows(
                ["f0_core", "f1_tenant"],
                ["f0_core", "f1_tenant"],
                ["f0_core", "f1_tenant"],
                migration_mode="incremental",
                database_verified_empty=False,
                expected_predecessor="f0_core",
            )
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_rows(
                [], ["f0_core"], ["f0_core"], migration_mode="initial",
                database_verified_empty=False, expected_predecessor=None
            )

    def test_target_configuration_errors_do_not_echo_url_or_credentials(self) -> None:
        env = _load_pure_environment_namespace()
        secret_url = "postgresql+psycopg://user:password@example.invalid/db"
        values = {
            "ORMP_FRESH_RDS_DATABASE_URL": "not-a-url",
            "ORMP_FRESH_RDS_EXPECTED_DATABASE": "db",
            "ORMP_FRESH_RDS_EXPECTED_ENVIRONMENT": "staging",
            "ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY": "endpoint",
            "ORMP_FRESH_RDS_EXPECTED_SERVER_IDENTITY": "server",
            "ORMP_FRESH_RDS_EXPECTED_SYSTEM_IDENTIFIER": "system",
            "ORMP_FRESH_RDS_APPROVED_DEPLOYMENT_IDENTITY": "approved",
        }
        with self.assertRaises(env.FreshRdsConfigurationError) as caught:
            env.load_target_configuration(values)
        self.assertNotIn(secret_url, str(caught.exception))
        self.assertNotIn("password", str(caught.exception))

    def test_environment_and_deployment_attestations_fail_closed(self) -> None:
        env = _load_pure_environment_namespace()
        target = env.FreshRdsTarget(
            "postgresql://u:p@host/db",
            "db",
            "staging",
            "endpoint.example",
            "host:5432",
            "system",
            "approved",
        )
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_environment_identity(target, None)
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_environment_identity(target, "production")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_deployment_identity(target, None)
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_deployment_identity(target, "unapproved")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_endpoint_identity(target, None)
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_endpoint_identity(target, "other.example")

    def test_empty_database_requires_empty_user_catalog(self) -> None:
        env = _load_pure_environment_namespace()
        connection = _CatalogConnection([("public", True)], [])
        rows, verified_empty = env._version_rows(connection)
        self.assertEqual(rows, [])
        self.assertFalse(rows.version_table_exists)
        self.assertTrue(verified_empty)
        self.assertGreaterEqual(len(connection.statements), 9)

    def test_non_empty_catalog_without_version_table_is_not_empty(self) -> None:
        env = _load_pure_environment_namespace()
        connection = _CatalogConnection([("public", True)], [("public", "companies", "r", 10)])
        self.assertEqual(env._version_rows(connection), ([], False))

    def test_custom_schema_is_not_acceptable_empty_state(self) -> None:
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError):
            env._version_rows(_CatalogConnection([("public", True), ("custom", True)], []))

    def test_user_defined_function_type_and_extension_are_not_empty(self) -> None:
        env = _load_pure_environment_namespace()
        cases = (
            ("pg_proc", [("public", 0, "user_fn", "f", 0, 0, 0)]),
            ("pg_type", [("public", 20, "user_enum", "e", 0, 0, 0)]),
            ("pg_extension", [("user_extension", "public")]),
            ("pg_extension", [("system_namespace_extension", "pg_catalog")]),
        )
        for key, rows in cases:
            with self.subTest(key=key):
                connection = _CatalogConnection(
                    [("public", True)], [], extras={key: rows}
                )
                self.assertEqual(env._version_rows(connection), ([], False))

    def test_additional_persistent_catalog_categories_are_inventory_checked(self) -> None:
        env = _load_pure_environment_namespace()
        cases = (
            ("pg_operator", [("public", "user_op")]),
            ("pg_opclass", [("public", "user_class", "btree")]),
            ("pg_opfamily", [("public", "user_family", "btree")]),
            ("pg_cast", [("public", "public")]),
            ("pg_conversion", [("public", "user_conversion")]),
            ("pg_foreign_data_wrapper", [("user_fdw",)]),
            ("pg_language", [("plpython3u",)]),
            ("pg_ts_config", [("public", "user_config")]),
            ("pg_ts_dict", [("public", "user_dictionary")]),
            ("pg_ts_parser", [("public", "user_parser")]),
            ("pg_ts_template", [("public", "user_template")]),
            ("pg_subscription", [("user_subscription",)]),
            ("pg_statistic_ext", [("public", "user_statistics")]),
            ("pg_default_acl", [(None, "r")]),
            ("pg_replication_origin", [("user_origin",)]),
            ("pg_transform", [("public", "1234")]),
        )
        for key, rows in cases:
            with self.subTest(key=key):
                self.assertEqual(
                    env._version_rows(
                        _CatalogConnection([("public", True)], [], extras={key: rows})
                    ),
                    ([], False),
                )
        allowed_languages = _CatalogConnection(
            [("public", True)], [], extras={"pg_language": [("internal",), ("c",), ("sql",), ("plpgsql",)]}
        )
        self.assertEqual(env._version_rows(allowed_languages), ([], True))

    def test_catalog_failure_in_each_inspection_stage_fails_closed(self) -> None:
        env = _load_pure_environment_namespace()
        for fragment in ("pg_namespace", "pg_class", "pg_proc", "pg_type", "pg_extension", "pg_operator", "pg_opclass", "pg_opfamily", "pg_cast", "pg_conversion", "pg_foreign_data_wrapper", "pg_language", "pg_ts_config", "pg_ts_dict", "pg_ts_parser", "pg_ts_template", "pg_subscription", "pg_statistic_ext", "pg_default_acl", "pg_replication_origin", "pg_transform", "pg_collation", "pg_event_trigger", "pg_foreign_server", "pg_publication", "pg_trigger", "pg_rewrite", "pg_policy", "pg_attribute", "pg_attrdef", "pg_constraint", "pg_index"):
            with self.subTest(fragment=fragment):
                with self.assertRaises(env.FreshRdsConfigurationError):
                    env._version_rows(
                        _CatalogConnection(
                            [("public", True)], [], failure_on=fragment
                        )
                    )

    def test_duplicate_or_unexpected_version_table_location_fails_closed(self) -> None:
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError):
            env._version_rows(
                _CatalogConnection(
                    [("public", True)],
                    [("public", "alembic_version", "r", 1, "p", False, False), ("public", "alembic_version", "r", 2, "p", False, False)],
                )
            )
        with self.assertRaises(env.FreshRdsConfigurationError):
            env._version_rows(
                _CatalogConnection(
                    [("public", True), ("other", True)],
                    [("other", "alembic_version", "r", 1, "p", False, False)],
                )
            )

    def test_version_query_failure_is_sanitized(self) -> None:
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError) as caught:
            env._version_rows(
                _CatalogConnection(
                    [("public", True)],
                    [("public", "alembic_version", "r", 1, "p", False, False)],
                    failure_on="version_num",
                    failure=RuntimeError("postgresql://user:secret@example.invalid/db"),
                )
            )
        self.assertNotIn("secret", str(caught.exception))
        self.assertNotIn("example.invalid", str(caught.exception))

    def test_version_table_structure_contract(self) -> None:
        env = _load_pure_environment_namespace()
        valid = {
            "version columns": [("version_num", "character varying(32)", True, 1, "", "")],
            "version defaults": [],
            "version constraints": [("alembic_version_pkc", "p", [1])],
            "version indexes": [("alembic_version_pkc", True, True, 1, "1")],
            "triggers": [],
            "rules": [],
            "policies": [],
        }
        env.validate_version_table_structure(valid)
        for key, value in (
            ("version columns", [("other", "character varying(32)", True, 1)]),
            ("version columns", [("version_num", "character varying(64)", True, 1)]),
            ("version constraints", []),
            ("version indexes", [("unexpected", True, False, 1, "1")]),
        ):
            with self.subTest(key=key, value=value):
                invalid = dict(valid)
                invalid[key] = value
                with self.assertRaises(env.FreshRdsConfigurationError):
                    env.validate_version_table_structure(invalid)

    def test_version_table_trigger_rule_and_policy_are_rejected(self) -> None:
        env = _load_pure_environment_namespace()
        relation = [("public", "alembic_version", "r", 100, "p", False, False)]
        valid_types = [
            ("public", 200, "alembic_version", "c", 100, 0, 201),
            ("public", 201, "_alembic_version", "b", 0, 200, 0),
        ]
        valid_structure = {
            "pg_type": valid_types,
            "pg_attribute": [("version_num", "character varying(32)", True, 1, "", "")],
            "pg_attrdef": [],
            "pg_constraint": [("alembic_version_pkc", "p", [1])],
            "pg_index": [("alembic_version_pkc", True, True, 1, "1")],
        }
        for key, rows in (
            ("pg_trigger", [("public", "alembic_version", "user_trigger", False)]),
            ("pg_rewrite", [("public", "alembic_version", "user_rule")]),
            ("pg_policy", [("public", "alembic_version", "user_policy")]),
        ):
            with self.subTest(key=key):
                with self.assertRaises(env.FreshRdsConfigurationError):
                    env._version_rows(
                        _CatalogConnection(
                            [("public", True)], relation,
                            extras={**valid_structure, key: rows},
                        )
                    )

    def test_catalog_dispatch_returns_the_correct_fixture_for_each_joined_query(self) -> None:
        connection = _CatalogConnection(
            [("public", True)],
            [("public", "alembic_version", "r", 100, "p", False, False)],
            versions=[("f0",)],
            extras={
                "pg_trigger": [("trigger",)],
                "pg_rewrite": [("rule",)],
                "pg_policy": [("policy",)],
                "pg_attribute": [("attribute",)],
                "pg_attrdef": [(1,)],
                "pg_constraint": [("constraint",)],
                "pg_index": [("index",)],
            },
        )
        cases = (
            ("SELECT c.oid FROM pg_catalog.pg_trigger AS t JOIN pg_catalog.pg_class AS c ON TRUE", "pg_trigger"),
            ("SELECT c.oid FROM pg_catalog.pg_rewrite AS r JOIN pg_catalog.pg_class AS c ON TRUE", "pg_rewrite"),
            ("SELECT c.oid FROM pg_catalog.pg_policy AS p JOIN pg_catalog.pg_class AS c ON TRUE", "pg_policy"),
            ("SELECT c.oid FROM pg_catalog.pg_class AS c", "objects"),
            ("SELECT a.attnum FROM pg_catalog.pg_attribute AS a", "pg_attribute"),
            ("SELECT con.oid FROM pg_catalog.pg_constraint AS con", "pg_constraint"),
            ("SELECT ind.indexrelid FROM pg_catalog.pg_index AS ind", "pg_index"),
        )
        for sql, fixture in cases:
            with self.subTest(fixture=fixture):
                rows = connection.execute(sql).fetchall()
                expected = connection.objects if fixture == "objects" else connection.extras[fixture]
                self.assertEqual(rows, expected)

    def test_valid_empty_version_table_is_accepted_end_to_end(self) -> None:
        env = _load_pure_environment_namespace()
        connection = _CatalogConnection(
            [("public", True)],
            [("public", "alembic_version", "r", 100, "p", False, False)],
            extras={
                "pg_type": [
                    ("public", 200, "alembic_version", "c", 100, 0, 201),
                    ("public", 201, "_alembic_version", "b", 0, 200, 0),
                ],
                "pg_attribute": [("version_num", "character varying(32)", True, 1, "", "")],
                "pg_attrdef": [],
                "pg_constraint": [("alembic_version_pkc", "p", [1])],
                "pg_index": [("alembic_version_pkc", True, True, 1, "1")],
            },
        )
        rows, verified_empty = env._version_rows(connection)
        self.assertEqual(rows, [])
        self.assertTrue(rows.version_table_exists)
        self.assertTrue(verified_empty)

    def test_builtin_plpgsql_extension_is_allowed_but_other_extensions_are_not(self) -> None:
        env = _load_pure_environment_namespace()
        connection = _CatalogConnection(
            [("public", True)], [], extras={"pg_extension": [("plpgsql", "pg_catalog")]}
        )
        rows, verified_empty = env._version_rows(connection)
        self.assertEqual(rows, [])
        self.assertFalse(rows.version_table_exists)
        self.assertTrue(verified_empty)

        unexpected = _CatalogConnection(
            [("public", True)], [], extras={"pg_extension": [("hstore", "pg_catalog")]}
        )
        self.assertEqual(env._version_rows(unexpected), ([], False))

    def test_existing_version_table_with_revision_is_distinguished(self) -> None:
        env = _load_pure_environment_namespace()
        connection = _CatalogConnection(
            [("public", True)],
            [("public", "alembic_version", "r", 100, "p", False, False)],
            versions=[("f0_core",)],
            extras={
                "pg_type": [
                    ("public", 200, "alembic_version", "c", 100, 0, 201),
                    ("public", 201, "_alembic_version", "b", 0, 200, 0),
                ],
                "pg_attribute": [("version_num", "character varying(32)", True, 1, "", "")],
                "pg_attrdef": [],
                "pg_constraint": [("alembic_version_pkc", "p", [1])],
                "pg_index": [("alembic_version_pkc", True, True, 1, "1")],
            },
        )
        rows, verified_empty = env._version_rows(connection)
        self.assertEqual(rows, ["f0_core"])
        self.assertTrue(rows.version_table_exists)
        self.assertFalse(verified_empty)

    def test_version_table_must_be_an_ordinary_permanent_table(self) -> None:
        env = _load_pure_environment_namespace()
        for relkind, persistence in (("p", "p"), ("r", "u"), ("r", "t")):
            with self.subTest(relkind=relkind, persistence=persistence):
                with self.assertRaises(env.FreshRdsConfigurationError):
                    env._version_rows(
                        _CatalogConnection(
                            [("public", True)],
                            [("public", "alembic_version", relkind, 100, persistence, False, False)],
                        )
                    )

    def test_version_table_rls_flags_and_default_generation_contract(self) -> None:
        env = _load_pure_environment_namespace()
        base = {
            "version columns": [("version_num", "character varying(32)", True, 1, "", "")],
            "version defaults": [],
            "version constraints": [("alembic_version_pkc", "p", [1])],
            "version indexes": [("alembic_version_pkc", True, True, 1, "1")],
            "triggers": [], "rules": [], "policies": [],
        }
        env.validate_version_table_structure(base)
        for columns in (
            [("version_num", "character varying(32)", True, 1, "a", "")],
            [("version_num", "character varying(32)", True, 1, "", "s")],
        ):
            with self.assertRaises(env.FreshRdsConfigurationError):
                env.validate_version_table_structure({**base, "version columns": columns})
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_table_structure({**base, "version defaults": [(1,)]})
        for flags in ((True, False), (False, True)):
            with self.assertRaises(env.FreshRdsConfigurationError):
                env._version_rows(
                    _CatalogConnection(
                        [("public", True)],
                        [("public", "alembic_version", "r", 100, "p", *flags)],
                        extras={
                            "pg_type": [("public", 200, "alembic_version", "c", 100, 0, 201), ("public", 201, "_alembic_version", "b", 0, 200, 0)],
                            "pg_attribute": base["version columns"],
                            "pg_attrdef": [],
                            "pg_constraint": base["version constraints"],
                            "pg_index": base["version indexes"],
                        },
                    )
                )

    def test_implicit_version_row_and_array_types_are_permitted(self) -> None:
        env = _load_pure_environment_namespace()
        rows = [
            ("public", 200, "alembic_version", "c", 100, 0, 201),
            ("public", 201, "_alembic_version", "b", 0, 200, 0),
        ]
        self.assertEqual(env.validate_type_inventory(rows, {100}), [])

    def test_custom_base_range_multirange_and_unrelated_composite_types_are_rejected(self) -> None:
        env = _load_pure_environment_namespace()
        rows = [
            ("public", 10, "custom_base", "b", 0, 0, 0),
            ("public", 11, "custom_range", "r", 0, 0, 0),
            ("public", 12, "custom_multirange", "m", 0, 0, 0),
            ("public", 13, "custom_record", "c", 999, 0, 0),
        ]
        self.assertEqual(len(env.validate_type_inventory(rows, {100})), 4)

    def test_revision_map_interface_incompatibility_fails_closed(self) -> None:
        env = _load_pure_environment_namespace()

        class UnsupportedScript:
            revision_map = object()

        with self.assertRaises(env.FreshRdsConfigurationError):
            env._all_script_revisions(UnsupportedScript())

    def test_installed_alembic_public_traversal_contract_is_available(self) -> None:
        from alembic.script import ScriptDirectory

        self.assertEqual(importlib.metadata.version("alembic"), "1.20.0")
        script = ScriptDirectory(str(FRESH_DIR))
        self.assertTrue(callable(script.get_heads))
        self.assertTrue(callable(script.walk_revisions))
        source = FRESH_ENV.read_text(encoding="utf-8")
        self.assertNotIn("._revision_map", source)

    def test_empty_target_scope_contract_is_explicit(self) -> None:
        report = (ROOT / "docs" / "database" / "part_b4a_6_empty_target_scope_contract.md").read_text(encoding="utf-8")
        for catalog in ("pg_seclabel", "pg_shseclabel", "pg_largeobject", "pg_db_role_setting", "pg_am", "pg_description", "pg_shdescription"):
            self.assertIn(catalog, report)

    def test_catalog_failure_and_incomplete_visibility_fail_closed(self) -> None:
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError):
            env._version_rows(_CatalogConnection([], [], failure=RuntimeError("secret-url")))
        with self.assertRaises(env.FreshRdsConfigurationError):
            env._version_rows(_CatalogConnection([("private", False)], []))

    def test_version_rows_use_actual_fresh_ancestry(self) -> None:
        env = _load_pure_environment_namespace()
        known = ["f0", "f1", "f2", "other"]
        ancestry = ["f0", "f1", "f2"]
        env.validate_version_rows(["f1"], known, ancestry, migration_mode="incremental", database_verified_empty=False, expected_predecessor="f1")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_rows(["other"], known, ancestry, migration_mode="incremental", database_verified_empty=False, expected_predecessor="other")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_rows(
                ["f1"], known, ancestry, migration_mode="incremental", database_verified_empty=False, expected_predecessor="f0"
            )

    def test_predecessor_authorization_is_explicit(self) -> None:
        env = _load_pure_environment_namespace()
        mode, predecessor = env.validate_predecessor_authorization(
            {"fresh_rds_migration_mode": "initial", "fresh_rds_initial_empty_approved": True},
            ["f0", "f1"],
        )
        self.assertEqual((mode, predecessor), ("initial", None))
        mode, predecessor = env.validate_predecessor_authorization(
            {"fresh_rds_migration_mode": "incremental", "fresh_rds_expected_predecessor": "f0"},
            ["f0", "f1"],
        )
        self.assertEqual((mode, predecessor), ("incremental", "f0"))
        env.validate_version_rows(
            [], ["f0", "f1"], ["f0", "f1"], migration_mode="initial",
            database_verified_empty=True, expected_predecessor=None
        )
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_version_rows(
                ["f0"], ["f0", "f1"], ["f0", "f1"], migration_mode="initial",
                database_verified_empty=True, expected_predecessor=None
            )
        for attrs in (
            {"fresh_rds_migration_mode": "incremental"},
            {"fresh_rds_migration_mode": "incremental", "fresh_rds_expected_predecessor": "head"},
            {"fresh_rds_migration_mode": "initial"},
        ):
            with self.subTest(attrs=attrs):
                with self.assertRaises(env.FreshRdsConfigurationError):
                    env.validate_predecessor_authorization(attrs, ["f0", "f1"])

    def test_f0_f1_f2_graph_uses_root_label_only(self) -> None:
        env = _load_pure_environment_namespace()

        class Revision:
            def __init__(self, revision, down_revision, labels):
                self.revision = revision
                self.down_revision = down_revision
                self.branch_labels = labels

        revisions = {
            "f0": Revision("f0", None, {"fresh_rds"}),
            "f1": Revision("f1", "f0", None),
            "f2": Revision("f2", "f1", None),
        }

        class RevisionMap:
            _revision_map = revisions

        class Script:
            revision_map = RevisionMap()

            def get_heads(self):
                return ["f2"]

            def get_revision(self, revision):
                return revisions[revision]

            def get_bases(self):
                return ["f0"]

            def walk_revisions(self, head, base):
                return [revisions["f2"], revisions["f1"], revisions["f0"]]

        self.assertEqual(env.validate_single_fresh_head(Script()), "f2")

    def test_multiple_roots_heads_and_disconnected_revisions_fail(self) -> None:
        env = _load_pure_environment_namespace()

        class Revision:
            def __init__(self, revision, down_revision, labels=None):
                self.revision = revision
                self.down_revision = down_revision
                self.branch_labels = labels

        class Script:
            def __init__(self, heads, bases, all_revisions, ancestry):
                self._heads = heads
                self._bases = bases
                self.revision_map = type("RevisionMap", (), {"_revision_map": all_revisions})()
                self.ancestry = ancestry

            def get_heads(self):
                return self._heads

            def get_bases(self):
                return self._bases

            def get_revision(self, revision):
                return self.revision_map._revision_map[revision]

            def walk_revisions(self, head, base):
                return self.ancestry

        root = Revision("f0", None, {"fresh_rds"})
        f1 = Revision("f1", "f0")
        f2 = Revision("f2", "f1")
        other = Revision("other", None, {"other"})
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_single_fresh_head(Script(["f2", "other"], ["f0", "other"], {"f0": root, "f1": f1, "f2": f2, "other": other}, [f2, f1, root]))
        # With Alembic's public API, a disconnected component is exposed as
        # its own head; the one-head validator must reject that state.
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_single_fresh_head(Script(["f2", "other"], ["f0", "other"], {"f0": root, "f1": f1, "f2": f2, "other": other}, [f2, f1, root]))

    def test_rds_endpoint_is_not_compared_to_server_ip(self) -> None:
        env = _load_pure_environment_namespace()
        target = env.FreshRdsTarget("url", "db", "staging", "rds.endpoint.example", "10.0.0.4:5432", "cluster-1", "approved")
        connection = _IdentityConnection(("db", "10.0.0.4", 5432, None, "cluster-1"))
        env.verify_runtime_database_identity(connection, target)
        wrong_endpoint = env.FreshRdsTarget("url", "db", "staging", "10.0.0.5", "10.0.0.4:5432", "cluster-1", "approved")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_endpoint_identity(wrong_endpoint, "rds.endpoint.example")

    def test_endpoint_hostname_normalization_binds_url_and_attestation(self) -> None:
        env = _load_pure_environment_namespace()
        values = {
            "ORMP_FRESH_RDS_DATABASE_URL": "postgresql://user:pass@RDS.EXAMPLE./db",
            "ORMP_FRESH_RDS_EXPECTED_DATABASE": "db",
            "ORMP_FRESH_RDS_EXPECTED_ENVIRONMENT": "staging",
            "ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY": "rds.example",
            "ORMP_FRESH_RDS_EXPECTED_SERVER_IDENTITY": "10.0.0.4:5432",
            "ORMP_FRESH_RDS_EXPECTED_SYSTEM_IDENTIFIER": "cluster-1",
            "ORMP_FRESH_RDS_APPROVED_DEPLOYMENT_IDENTITY": "approved",
        }
        target = env.load_target_configuration(values)
        self.assertEqual(target.expected_endpoint_identity, "rds.example")
        self.assertEqual(env.normalize_endpoint_identity("RDS.Example."), "rds.example")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.load_target_configuration({**values, "ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY": "proxy.example"})
        proxy_values = {**values, "ORMP_FRESH_RDS_DATABASE_URL": "postgresql://user:pass@PROXY.EXAMPLE/db", "ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY": "proxy.example"}
        self.assertEqual(env.load_target_configuration(proxy_values).expected_endpoint_identity, "proxy.example")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.load_target_configuration({**proxy_values, "ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY": "underlying-rds.example"})

    def test_missing_or_restricted_cluster_identity_fails_closed(self) -> None:
        env = _load_pure_environment_namespace()
        target = env.FreshRdsTarget("url", "db", "staging", "endpoint", "10.0.0.4:5432", "cluster-1", "approved")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_runtime_database_identity(
                _IdentityConnection(("db", "10.0.0.4", 5432, "name", None)), target
            )
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.verify_runtime_database_identity(
                _IdentityConnection(failure=RuntimeError("postgresql://secret")), target
            )

    def test_identity_check_precedes_version_inspection_in_runtime_path(self) -> None:
        source = FRESH_ENV.read_text(encoding="utf-8")
        self.assertLess(
            source.index("verify_runtime_database_identity(connection, target)"),
            source.index("rows, database_verified_empty = _version_rows(connection)"),
        )

    def test_offline_approval_is_required_without_network_access(self) -> None:
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError):
            env.validate_offline_approval({}, {})
        env.validate_offline_approval(
            {"ORMP_FRESH_RDS_OFFLINE_APPROVED": "1"},
            {"fresh_rds_offline_identity_reviewed": True},
        )

    def test_fresh_head_validator_requires_exactly_one_connected_head(self) -> None:
        env = _load_pure_environment_namespace()

        class Revision:
            def __init__(self, revision, down_revision, labels):
                self.revision = revision
                self.down_revision = down_revision
                self.branch_labels = labels

        revisions = {
            "f0": Revision("f0", None, {"fresh_rds"}),
            "f1": Revision("f1", "f0", None),
        }

        class RevisionMap:
            _revision_map = revisions

        class Script:
            revision_map = RevisionMap()

            def get_heads(self):
                return ["f1"]

            def get_revision(self, revision):
                return revisions[revision]

            def get_bases(self):
                return ["f0"]

            def walk_revisions(self, head, base):
                return [revisions["f1"], revisions["f0"]]

        self.assertEqual(env.validate_single_fresh_head(Script()), "f1")


if __name__ == "__main__":
    unittest.main()
