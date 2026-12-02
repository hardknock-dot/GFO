"""Regression checks for loading the fresh-RDS environment with Alembic's loader."""

import ast
from pathlib import Path
import tempfile
import unittest

from alembic.util.pyfiles import load_python_file


ROOT = Path(__file__).resolve().parents[2]
ENV = ROOT / "backend" / "alembic_fresh_rds" / "env.py"


def _without_execution_entrypoint(source: str) -> str:
    tree = ast.parse(source)
    tree.body = [
        node for node in tree.body
        if not (
            isinstance(node, ast.If)
            and isinstance(node.test, ast.Call)
            and isinstance(node.test.func, ast.Attribute)
            and node.test.func.attr == "is_offline_mode"
        )
    ]
    return ast.unparse(tree) + "\n"


class FreshRdsEnvironmentCompatibilityTests(unittest.TestCase):
    def test_alembic_loader_can_load_environment_without_sys_modules_registration(self):
        with tempfile.TemporaryDirectory(prefix="ormp-f0-2-") as temp_dir:
            temp_path = Path(temp_dir)
            (temp_path / "env.py").write_text(
                _without_execution_entrypoint(ENV.read_text(encoding="utf-8")),
                encoding="utf-8",
            )
            module = load_python_file(temp_path, "env.py")

        target = module.FreshRdsTarget(
            "postgresql://redacted",
            "ormp_rehearsal",
            "local-disposable-rehearsal",
            "127.0.0.1",
            "127.0.0.1:55074",
            "cluster-identity",
            "approved-deployment",
        )
        self.assertEqual(target.expected_database, "ormp_rehearsal")
        self.assertEqual(target.expected_system_identifier, "cluster-identity")
        self.assertEqual(target.approved_deployment_identity, "approved-deployment")
        with self.assertRaises(AttributeError):
            target.expected_database = "other"

    def test_target_validation_semantics_remain_fail_closed(self):
        with tempfile.TemporaryDirectory(prefix="ormp-f0-2-") as temp_dir:
            temp_path = Path(temp_dir)
            (temp_path / "env.py").write_text(
                _without_execution_entrypoint(ENV.read_text(encoding="utf-8")),
                encoding="utf-8",
            )
            module = load_python_file(temp_path, "env.py")

        values = {
            "ORMP_FRESH_RDS_DATABASE_URL": "postgresql://127.0.0.1/ormp_rehearsal",
            "ORMP_FRESH_RDS_EXPECTED_DATABASE": "ormp_rehearsal",
            "ORMP_FRESH_RDS_EXPECTED_ENVIRONMENT": "local-disposable-rehearsal",
            "ORMP_FRESH_RDS_EXPECTED_ENDPOINT_IDENTITY": "127.0.0.1",
            "ORMP_FRESH_RDS_EXPECTED_SERVER_IDENTITY": "127.0.0.1:55074",
            "ORMP_FRESH_RDS_EXPECTED_SYSTEM_IDENTIFIER": "cluster-identity",
            "ORMP_FRESH_RDS_APPROVED_DEPLOYMENT_IDENTITY": "approved-deployment",
        }
        target = module.load_target_configuration(values)
        self.assertEqual(target.expected_endpoint_identity, "127.0.0.1")
        with self.assertRaises(module.FreshRdsConfigurationError):
            module.verify_deployment_identity(target, "wrong-deployment")
        with self.assertRaises(module.FreshRdsConfigurationError):
            module.verify_environment_identity(target, "wrong-environment")

    def test_server_identity_normalizes_ipv4_and_ipv6_cidr_forms(self):
        with tempfile.TemporaryDirectory(prefix="ormp-f0-2-") as temp_dir:
            temp_path = Path(temp_dir)
            (temp_path / "env.py").write_text(
                _without_execution_entrypoint(ENV.read_text(encoding="utf-8")),
                encoding="utf-8",
            )
            module = load_python_file(temp_path, "env.py")

        self.assertEqual(
            module._parse_server_identity("127.0.0.1:64399"),
            ("127.0.0.1", 64399),
        )
        self.assertEqual(
            module._parse_server_identity("[2001:db8::1]:5432"),
            ("2001:db8::1", 5432),
        )
        self.assertEqual(
            module._normalize_server_address("127.0.0.1/32"), "127.0.0.1"
        )
        self.assertEqual(
            module._normalize_server_address("2001:db8::1/128"), "2001:db8::1"
        )

    def test_server_identity_runtime_comparison_is_strict(self):
        with tempfile.TemporaryDirectory(prefix="ormp-f0-2-") as temp_dir:
            temp_path = Path(temp_dir)
            (temp_path / "env.py").write_text(
                _without_execution_entrypoint(ENV.read_text(encoding="utf-8")),
                encoding="utf-8",
            )
            module = load_python_file(temp_path, "env.py")

        class Rows:
            def one(self):
                return ("db", "127.0.0.1/32", 64399, None, "cluster-1")

        class Connection:
            def execute(self, _statement):
                return Rows()

        target = module.FreshRdsTarget(
            "url", "db", "staging", "endpoint", "127.0.0.1:64399", "cluster-1", "approved"
        )
        module.verify_runtime_database_identity(Connection(), target)

        for expected in ("127.0.0.2:64399", "127.0.0.1:64398", "not-an-address:64399", "127.0.0.1:99999"):
            with self.subTest(expected=expected):
                invalid_target = target._replace(expected_server_identity=expected)
                with self.assertRaises(module.FreshRdsConfigurationError):
                    module.verify_runtime_database_identity(Connection(), invalid_target)

        class InvalidAddressConnection:
            def execute(self, _statement):
                class InvalidRows:
                    def one(self):
                        return ("db", "not-an-address", 64399, None, "cluster-1")
                return InvalidRows()

        with self.assertRaises(module.FreshRdsConfigurationError):
            module.verify_runtime_database_identity(InvalidAddressConnection(), target)


if __name__ == "__main__":
    unittest.main()
