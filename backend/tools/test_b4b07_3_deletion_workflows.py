"""Static checks for B4B-07.3 deletion-policy alignment.

These checks read source and parse AST only. They do not import the application,
create a database engine, or contact a database.
"""

import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


def _read(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


def _function_source(relative_path: str, function_name: str) -> str:
    source = _read(relative_path)
    tree = ast.parse(source, filename=relative_path)
    node = next(node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef) and node.name == function_name)
    return ast.get_source_segment(source, node) or ""


class B4B073DeletionWorkflowTests(unittest.TestCase):
    def test_company_deletion_preflights_restrict_dependencies(self):
        source = _function_source("backend/app/services/company_service.py", "delete_company")
        for table in (
            "schedules", "visa_details", "travel_arrangements", "missed_schedules",
            "review_tasks", "delete_requests", "bulk_uploads",
            "engineer_status_change_requests", "deployment_diary",
            "ion_skill_experiences", "ion_skill_assessments",
        ):
            self.assertIn(table, source)
        self.assertIn("HTTP_409_CONFLICT", source)
        self.assertIn("Company cannot be deleted because dependent records exist", source)
        self.assertNotIn("DELETE FROM bulk_uploads", source)
        self.assertNotIn("DELETE FROM delete_requests", source)
        self.assertEqual(source.count("db.commit()"), 1)

    def test_engineer_deletion_blocks_restrict_dependencies(self):
        source = _read("backend/app/services/engineer_service.py")
        for table in ("schedules", "visa_details", "review_tasks", "deployment_diary", "ion_skill_assessments"):
            self.assertIn(table, source)
        self.assertIn("HTTP_409_CONFLICT", source)
        self.assertIn("Engineer cannot be deleted because dependent records exist", source)
        self.assertNotIn("DELETE FROM schedules", source)
        self.assertNotIn("DELETE FROM visa_details", source)
        self.assertNotIn("DELETE FROM engineer_deletion_requests", source)
        self.assertIn("UPDATE engineer_deletion_requests SET engineer_id = NULL", source)
        self.assertIn("commit: bool = True", source)
        self.assertIn("commit=False", source)

    def test_company_deletion_preserves_other_memberships(self):
        source = _function_source("backend/app/services/company_service.py", "delete_company")
        self.assertIn("NOT EXISTS", source)
        self.assertIn("user_companies.company_id <> :cid", source)
        self.assertIn("UPDATE users SET company_id = NULL WHERE company_id = :cid", source)
        self.assertIn("role NOT IN ('Main Admin', 'Global Admin')", source)

    def test_engineer_request_approval_owns_one_transaction(self):
        source = _function_source(
            "backend/app/services/engineer_deletion_request_service.py",
            "approve_deletion_request",
        )
        self.assertIn("commit=False", source)
        self.assertIn("db.commit()", source)
        self.assertIn("db.rollback()", source)
        self.assertIn("no changes were committed", source)

    def test_delete_request_approval_preserves_blocked_requests(self):
        source = _read("backend/app/services/delete_request_service.py")
        self.assertIn("delete_engineer(", source)
        self.assertIn("exclude_request_id=req.request_id", source)
        self.assertIn("Schedule cannot be deleted because dependent records exist", source)
        self.assertIn("Unsupported delete request entity type", source)
        self.assertIn("to delete was not found", source)
        self.assertIn("commit=False", source)
        self.assertIn("no changes were committed", source)
        self.assertIn("enforce_company_isolation(db, reviewer, req.company_id)", source)

    def test_workflow_sources_parse_without_importing_application(self):
        for path in (
            "backend/app/services/company_service.py",
            "backend/app/services/engineer_service.py",
            "backend/app/services/delete_request_service.py",
            "backend/tools/test_b4b07_3_deletion_workflows.py",
        ):
            ast.parse(_read(path), filename=path)


if __name__ == "__main__":
    unittest.main()
