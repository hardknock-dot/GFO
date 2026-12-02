"""Static/mock regression checks for fresh-RDS migration execution."""

import ast
from pathlib import Path
import types
import unittest

from alembic.script import ScriptDirectory


ROOT = Path(__file__).resolve().parents[2]
ENV = ROOT / "backend" / "alembic_fresh_rds" / "env.py"
INI = ROOT / "backend" / "alembic_fresh_rds.ini"


def _load_pure_environment_namespace() -> types.ModuleType:
    tree = ast.parse(ENV.read_text(encoding="utf-8"))
    tree.body = [
        node for node in tree.body
        if not (
            isinstance(node, ast.If)
            and isinstance(node.test, ast.Call)
            and isinstance(node.test.func, ast.Attribute)
            and node.test.func.attr == "is_offline_mode"
        )
    ]
    module = types.ModuleType("fresh_rds_noop_test")
    module.__file__ = str(ENV)
    exec(compile(tree, str(ENV), "exec"), module.__dict__)
    return module


class _Rows:
    def __init__(self, rows):
        self.rows = rows

    def fetchall(self):
        return list(self.rows)


class _Connection:
    def __init__(self, rows=None, failure=None):
        self.rows = rows or []
        self.failure = failure

    def execute(self, _statement):
        if self.failure:
            raise self.failure
        return _Rows(self.rows)


class FreshRdsSilentNoopTests(unittest.TestCase):
    def test_validation_transaction_ends_before_alembic_and_post_run_verification(self):
        tree = ast.parse(ENV.read_text(encoding="utf-8"))
        function = next(
            node for node in tree.body
            if isinstance(node, ast.FunctionDef) and node.name == "run_migrations_online"
        )
        rollback = next(
            node for node in ast.walk(function)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "connection"
            and node.func.attr == "rollback"
        )
        configure = next(
            node for node in ast.walk(function)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "context"
            and node.func.attr == "configure"
        )
        migration = next(
            node for node in ast.walk(function)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "context"
            and node.func.attr == "run_migrations"
        )
        verify = next(
            node for node in ast.walk(function)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "_verify_applied_revision"
        )
        validation = next(
            node for node in ast.walk(function)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "validate_version_rows"
        )
        migration_transaction = next(
            node for node in ast.walk(function)
            if isinstance(node, ast.With)
            and any(
                isinstance(item.context_expr, ast.Call)
                and isinstance(item.context_expr.func, ast.Attribute)
                and isinstance(item.context_expr.func.value, ast.Name)
                and item.context_expr.func.value.id == "context"
                and item.context_expr.func.attr == "begin_transaction"
                for item in node.items
            )
        )

        self.assertLess(validation.lineno, rollback.lineno)
        self.assertLess(rollback.lineno, configure.lineno)
        self.assertLess(configure.lineno, migration.lineno)
        self.assertGreater(verify.lineno, migration_transaction.end_lineno)

    def test_script_directory_and_explicit_callback_produce_all_steps(self):
        env = _load_pure_environment_namespace()
        script = ScriptDirectory(str(ROOT / "backend" / "alembic_fresh_rds"))
        steps = env._fresh_upgrade_steps(script, "f5_integrity", (), None)
        self.assertEqual(
            [step.revision.revision for step in steps],
            [
                "f0_core", "f1_tenant_settings", "f2_operational",
                "f3_audit_requests", "f4_ion_upload", "f5_integrity",
            ],
        )

    def test_post_run_verification_rejects_missing_or_wrong_revision(self):
        env = _load_pure_environment_namespace()
        with self.assertRaises(env.FreshRdsConfigurationError):
            env._verify_applied_revision(_Connection(), "f5_integrity")
        with self.assertRaises(env.FreshRdsConfigurationError):
            env._verify_applied_revision(_Connection([("f4_ion_upload",)]), "f5_integrity")

    def test_post_run_verification_accepts_exact_single_target_revision(self):
        env = _load_pure_environment_namespace()
        env._verify_applied_revision(_Connection([("f5_integrity",)]), "f5_integrity")

    def test_post_run_verification_sanitizes_query_failures(self):
        env = _load_pure_environment_namespace()
        with self.assertRaisesRegex(
            env.FreshRdsConfigurationError,
            "Fresh-RDS migration did not produce a verifiable version table",
        ):
            env._verify_applied_revision(
                _Connection(failure=RuntimeError("postgresql://secret")),
                "f5_integrity",
            )


if __name__ == "__main__":
    unittest.main()
