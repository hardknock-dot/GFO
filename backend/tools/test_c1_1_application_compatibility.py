"""Static regression checks for C1.1 application compatibility fixes."""

import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


def _source(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


class C11ApplicationCompatibilityTests(unittest.TestCase):
    def test_username_model_declares_nullable_partial_case_insensitive_index(self):
        source = _source("backend/app/models/user.py")
        self.assertIn('username: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)', source)
        self.assertNotIn("username: Mapped[Optional[str]] = mapped_column(String(100), unique=True", source)
        self.assertIn('"uq_users_username_lower"', source)
        self.assertIn('text("lower(username)")', source)
        self.assertIn('text("username IS NOT NULL")', source)

    def test_creation_and_update_paths_use_username_normalization(self):
        service = _source("backend/app/services/user_service.py")
        users_router = _source("backend/app/routers/users.py")
        admin_service = _source("backend/app/services/admin_service.py")
        self.assertIn("def normalize_username", service)
        self.assertIn("clean_username = normalize_username(username)", service)
        self.assertIn("normalized_username = normalize_username(req.username)", users_router)
        self.assertIn("normalized_username = normalize_username(payload[\"username\"])", admin_service)
        tree = ast.parse(service)
        function = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "normalize_username")
        self.assertTrue(any(isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "lower" for n in ast.walk(function)))

    def test_health_diagnostic_uses_imported_engine(self):
        source = _source("backend/app/routers/health.py")
        self.assertIn("from app.database import engine, get_db", source)
        self.assertIn("getattr(engine.url, \"host\", \"\")", source)
        self.assertIn("getattr(engine.url, \"port\", \"\")", source)

    def test_legacy_user_deletion_contract_fails_closed(self):
        source = _source("backend/app/routers/users.py")
        self.assertIn("to_regclass('public.general_delete_requests')", source)
        self.assertIn("HTTP_501_NOT_IMPLEMENTED", source)
        self.assertIn("legacy deletion contract could not be verified", source)
        self.assertNotIn("DELETE FROM general_delete_requests", source)

    def test_local_credential_export_guard_remains(self):
        database = _source("backend/app/database.py")
        export_service = _source("backend/app/services/engineer_credential_export_service.py")
        self.assertIn("ALLOWED_STAGING_DB: str = \"ormp_staging\"", database)
        self.assertIn("verify_local_staging_database(db)", export_service)


if __name__ == "__main__":
    unittest.main()
