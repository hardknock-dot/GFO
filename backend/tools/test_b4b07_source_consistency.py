"""Static checks for the source-level B4B-07 reconciliation.

This test intentionally parses source text with the stdlib AST only. It does
not import application modules, create a SQLAlchemy engine, or contact a
database.
"""

import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
MODELS = ROOT / "backend" / "app" / "models"


def _read(relative_path: str) -> str:
    return (ROOT / relative_path).read_text(encoding="utf-8")


def _foreign_keys(relative_path: str):
    tree = ast.parse(_read(relative_path), filename=relative_path)
    result = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        if not isinstance(node.func, ast.Name) or node.func.id != "ForeignKey":
            continue
        if not node.args or not isinstance(node.args[0], ast.Constant):
            continue
        target = node.args[0].value
        ondelete = None
        for keyword in node.keywords:
            if keyword.arg == "ondelete" and isinstance(keyword.value, ast.Constant):
                ondelete = keyword.value.value
        result[target] = ondelete
    return result


def _field_foreign_keys(relative_path: str):
    tree = ast.parse(_read(relative_path), filename=relative_path)
    result = {}
    for node in ast.walk(tree):
        if not isinstance(node, (ast.AnnAssign, ast.Assign)):
            continue
        target = node.target if isinstance(node, ast.AnnAssign) else node.targets[0]
        if not isinstance(target, ast.Name) or not isinstance(node.value, ast.Call):
            continue
        if not isinstance(node.value.func, ast.Name) or node.value.func.id != "mapped_column":
            continue
        for child in ast.walk(node.value):
            if not isinstance(child, ast.Call) or not isinstance(child.func, ast.Name):
                continue
            if child.func.id != "ForeignKey" or not child.args:
                continue
            if not isinstance(child.args[0], ast.Constant):
                continue
            ondelete = None
            for keyword in child.keywords:
                if keyword.arg == "ondelete" and isinstance(keyword.value, ast.Constant):
                    ondelete = keyword.value.value
            result[target.id] = (child.args[0].value, ondelete)
    return result


def _all_field_foreign_keys():
    result = {}
    for path in MODELS.glob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for class_node in (node for node in tree.body if isinstance(node, ast.ClassDef)):
            table = next(
                (
                    item.value.value
                    for item in class_node.body
                    if isinstance(item, ast.Assign)
                    and any(isinstance(target, ast.Name) and target.id == "__tablename__" for target in item.targets)
                    and isinstance(item.value, ast.Constant)
                ),
                None,
            )
            if not table:
                continue
            for node in class_node.body:
                if not isinstance(node, (ast.AnnAssign, ast.Assign)):
                    continue
                target = node.target if isinstance(node, ast.AnnAssign) else node.targets[0]
                if not isinstance(target, ast.Name) or not isinstance(node.value, ast.Call):
                    continue
                if not isinstance(node.value.func, ast.Name) or node.value.func.id != "mapped_column":
                    continue
                for child in ast.walk(node.value):
                    if not isinstance(child, ast.Call) or not isinstance(child.func, ast.Name):
                        continue
                    if child.func.id != "ForeignKey" or not child.args:
                        continue
                    if not isinstance(child.args[0], ast.Constant):
                        continue
                    ondelete = None
                    for keyword in child.keywords:
                        if keyword.arg == "ondelete" and isinstance(keyword.value, ast.Constant):
                            ondelete = keyword.value.value
                    result[(table, target.id)] = (child.args[0].value, ondelete)
    return result


APPROVED_RELATIONSHIPS = {
    ("users", "company_id"): ("companies.company_id", "SET NULL"),
    ("users", "engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("user_companies", "user_id"): ("users.user_id", "CASCADE"),
    ("user_companies", "company_id"): ("companies.company_id", "CASCADE"),
    ("engineers", "company_id"): None,
    ("schedules", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("schedules", "senior_engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("schedules", "owner_id"): ("users.user_id", "SET NULL"),
    ("skills", "engineer_id"): None,
    ("visa_details", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("visa_details", "owner_id"): ("users.user_id", "SET NULL"),
    ("leaves", "engineer_id"): None,
    ("leaves", "owner_id"): ("users.user_id", "SET NULL"),
    ("travel_arrangements", "schedule_id"): ("schedules.schedule_id", "RESTRICT"),
    ("travel_arrangements", "owner_id"): ("users.user_id", "SET NULL"),
    ("performances", "schedule_id"): None,
    ("performances", "owner_id"): ("users.user_id", "SET NULL"),
    ("missed_schedules", "schedule_id"): ("schedules.schedule_id", "RESTRICT"),
    ("missed_schedules", "owner_id"): ("users.user_id", "SET NULL"),
    ("review_tasks", "company_id"): ("companies.company_id", "RESTRICT"),
    ("review_tasks", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("review_tasks", "reviewed_by"): ("users.user_id", "SET NULL"),
    ("audit_logs", "user_id"): None,
    ("audit_logs", "company_id"): None,
    ("delete_requests", "requested_by"): None,
    ("delete_requests", "company_id"): ("companies.company_id", "RESTRICT"),
    ("delete_requests", "reviewed_by"): None,
    ("delete_requests", "entity_id"): None,
    ("engineer_deletion_requests", "engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("engineer_deletion_requests", "requested_by"): ("users.user_id", "RESTRICT"),
    ("engineer_deletion_requests", "company_id"): ("companies.company_id", "CASCADE"),
    ("engineer_deletion_requests", "reviewed_by"): ("users.user_id", "SET NULL"),
    ("engineer_status_change_requests", "engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("engineer_status_change_requests", "requested_by"): ("users.user_id", "RESTRICT"),
    ("engineer_status_change_requests", "company_id"): ("companies.company_id", "RESTRICT"),
    ("engineer_status_change_requests", "reviewed_by"): ("users.user_id", "SET NULL"),
    ("bulk_uploads", "company_id"): ("companies.company_id", "RESTRICT"),
    ("bulk_uploads", "uploaded_by"): ("users.user_id", "SET NULL"),
    ("deployment_diary", "engineer_id"): ("engineers.engineer_id", None),
    ("deployment_diary", "company_id"): ("companies.company_id", None),
    ("deployment_diary", "schedule_id"): ("schedules.schedule_id", "SET NULL"),
    ("company_settings", "company_id"): ("companies.company_id", "CASCADE"),
    ("company_theme_settings", "company_id"): ("companies.company_id", "CASCADE"),
    ("ion_skill_experiences", "engineer_id"): ("engineers.engineer_id", "CASCADE"),
    ("ion_skill_experiences", "company_id"): ("companies.company_id", "RESTRICT"),
    ("ion_skill_assessments", "experience_id"): ("ion_skill_experiences.experience_id", "CASCADE"),
    ("ion_skill_assessments", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("ion_skill_assessments", "company_id"): ("companies.company_id", "RESTRICT"),
    ("ion_skill_assessments", "tool_id"): ("ion_skill_tools.tool_id", "RESTRICT"),
}


class B4B07SourceConsistencyTests(unittest.TestCase):
    def test_all_approved_relationships_match_model_metadata(self):
        self.assertEqual(len(APPROVED_RELATIONSHIPS), 49)
        actual = _all_field_foreign_keys()
        for relationship, expected in APPROVED_RELATIONSHIPS.items():
            if expected is None:
                self.assertNotIn(relationship, actual, relationship)
            else:
                self.assertEqual(actual.get(relationship), expected, relationship)

    def test_explicit_model_actions_match_approved_decisions(self):
        expected = {
            "backend/app/models/user.py": {
                "engineer_id": ("engineers.engineer_id", "SET NULL"),
            },
            "backend/app/models/bulk_upload.py": {
                "uploaded_by": ("users.user_id", "SET NULL"),
            },
            "backend/app/models/company_theme.py": {
                "company_id": ("companies.company_id", "CASCADE"),
            },
            "backend/app/models/deployment_diary.py": {
                "schedule_id": ("schedules.schedule_id", "SET NULL"),
            },
            "backend/app/models/review_task.py": {
                "company_id": ("companies.company_id", "RESTRICT"),
                "engineer_id": ("engineers.engineer_id", "RESTRICT"),
            },
            "backend/app/models/engineer_deletion_request.py": {
                "requested_by": ("users.user_id", "RESTRICT"),
            },
            "backend/app/models/engineer_status_change_request.py": {
                "requested_by": ("users.user_id", "RESTRICT"),
                "company_id": ("companies.company_id", "RESTRICT"),
            },
            "backend/app/models/ion_skill.py": {
                "company_id": ("companies.company_id", "RESTRICT"),
                "engineer_id": ("engineers.engineer_id", "RESTRICT"),
            },
        }
        for path, targets in expected.items():
            actual = _field_foreign_keys(path)
            for field, expected_value in targets.items():
                self.assertEqual(actual.get(field), expected_value, f"{path}: {field}")

    def test_no_new_fk_relationships_remain_application_enforced(self):
        self.assertNotIn("company_id", _field_foreign_keys("backend/app/models/engineer.py"))
        self.assertIn("engineer_id", _field_foreign_keys("backend/app/models/schedule.py"))
        self.assertNotIn("engineer_id", _field_foreign_keys("backend/app/models/skill.py"))
        self.assertNotIn("engineer_id", _field_foreign_keys("backend/app/models/leave.py"))
        self.assertIn("schedule_id", _field_foreign_keys("backend/app/models/travel.py"))
        self.assertNotIn("schedule_id", _field_foreign_keys("backend/app/models/performance.py"))
        actual = _field_foreign_keys("backend/app/models/missed_schedule.py")
        self.assertEqual(actual.get("schedule_id"), ("schedules.schedule_id", "RESTRICT"))

    def test_deletion_paths_have_no_runtime_ddl_and_use_current_membership_table(self):
        company_service = _read("backend/app/services/company_service.py")
        users_router = _read("backend/app/routers/users.py")
        self.assertNotIn("ALTER TABLE", company_service)
        self.assertNotIn("ALTER TABLE", users_router)
        self.assertIn("DELETE FROM user_companies", users_router)
        self.assertIn("general_delete_requests", users_router)

    def test_travel_references_use_the_declared_model_name(self):
        for path in (
            "backend/app/services/auth_service.py",
            "backend/app/services/delete_request_service.py",
        ):
            source = _read(path)
            self.assertNotIn("TravelArrangement", source)
            self.assertIn("from app.models.travel import Travel", source)

    def test_bulk_upload_reference_is_nullable_set_null(self):
        source = _read("backend/app/models/bulk_upload.py")
        self.assertIn('ForeignKey("users.user_id", ondelete="SET NULL")', source)
        self.assertIn("nullable=True", source[source.index("uploaded_by"):])

    def test_bulk_upload_response_owner_is_nullable(self):
        source = _read("backend/app/schemas/bulk_upload.py")
        self.assertIn("uploaded_by: Optional[UUID]", source)


if __name__ == "__main__":
    unittest.main()
