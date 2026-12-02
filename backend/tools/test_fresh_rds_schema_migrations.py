"""Offline checks for the complete fresh-RDS F0-F5 schema chain.

The checks parse migration source and, where available, inspect Alembic's
revision graph.  They never import the application and never create a DB
engine or execute migration operations.
"""

from __future__ import annotations

import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
VERSIONS = ROOT / "backend" / "alembic_fresh_rds" / "versions"
REVISION_FILES = [
    VERSIONS / "f0_core_fresh_schema.py",
    VERSIONS / "f1_tenant_settings.py",
    VERSIONS / "f2_operational.py",
    VERSIONS / "f3_audit_requests.py",
    VERSIONS / "f4_ion_upload.py",
    VERSIONS / "f5_integrity.py",
]

EXPECTED_TABLES = {
    "companies", "users", "user_companies", "company_settings",
    "company_theme_settings", "engineers", "skills", "schedules",
    "visa_details", "leaves", "travel_arrangements", "performances",
    "missed_schedules", "audit_logs", "delete_requests",
    "engineer_deletion_requests", "engineer_status_change_requests",
    "deployment_diary", "review_tasks", "ion_skill_tools",
    "ion_skill_experiences", "ion_skill_assessments", "bulk_uploads",
}

EXPECTED_CHAIN = [
    ("f0_core", None),
    ("f1_tenant_settings", "f0_core"),
    ("f2_operational", "f1_tenant_settings"),
    ("f3_audit_requests", "f2_operational"),
    ("f4_ion_upload", "f3_audit_requests"),
    ("f5_integrity", "f4_ion_upload"),
]

NO_NEW_FK = {
    ("engineers", "company_id"),
    ("skills", "engineer_id"),
    ("leaves", "engineer_id"),
    ("performances", "schedule_id"),
    ("audit_logs", "user_id"),
    ("audit_logs", "company_id"),
    ("delete_requests", "requested_by"),
    ("delete_requests", "reviewed_by"),
    ("delete_requests", "entity_id"),
}

APPROVED_FK = {
    ("users", "company_id"): ("companies.company_id", "SET NULL"),
    ("users", "engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("user_companies", "user_id"): ("users.user_id", "CASCADE"),
    ("user_companies", "company_id"): ("companies.company_id", "CASCADE"),
    ("schedules", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("schedules", "senior_engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("schedules", "owner_id"): ("users.user_id", "SET NULL"),
    ("visa_details", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("visa_details", "owner_id"): ("users.user_id", "SET NULL"),
    ("leaves", "owner_id"): ("users.user_id", "SET NULL"),
    ("travel_arrangements", "schedule_id"): ("schedules.schedule_id", "RESTRICT"),
    ("travel_arrangements", "owner_id"): ("users.user_id", "SET NULL"),
    ("performances", "owner_id"): ("users.user_id", "SET NULL"),
    ("missed_schedules", "schedule_id"): ("schedules.schedule_id", "RESTRICT"),
    ("missed_schedules", "owner_id"): ("users.user_id", "SET NULL"),
    ("review_tasks", "company_id"): ("companies.company_id", "RESTRICT"),
    ("review_tasks", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("review_tasks", "reviewed_by"): ("users.user_id", "SET NULL"),
    ("delete_requests", "company_id"): ("companies.company_id", "RESTRICT"),
    ("engineer_deletion_requests", "engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("engineer_deletion_requests", "requested_by"): ("users.user_id", "RESTRICT"),
    ("engineer_deletion_requests", "company_id"): ("companies.company_id", "CASCADE"),
    ("engineer_deletion_requests", "reviewed_by"): ("users.user_id", "SET NULL"),
    ("engineer_status_change_requests", "engineer_id"): ("engineers.engineer_id", "SET NULL"),
    ("engineer_status_change_requests", "requested_by"): ("users.user_id", "RESTRICT"),
    ("engineer_status_change_requests", "company_id"): ("companies.company_id", "RESTRICT"),
    ("engineer_status_change_requests", "reviewed_by"): ("users.user_id", "SET NULL"),
    ("deployment_diary", "engineer_id"): ("engineers.engineer_id", "NO ACTION"),
    ("deployment_diary", "company_id"): ("companies.company_id", "NO ACTION"),
    ("deployment_diary", "schedule_id"): ("schedules.schedule_id", "SET NULL"),
    ("company_settings", "company_id"): ("companies.company_id", "CASCADE"),
    ("company_theme_settings", "company_id"): ("companies.company_id", "CASCADE"),
    ("ion_skill_experiences", "engineer_id"): ("engineers.engineer_id", "CASCADE"),
    ("ion_skill_experiences", "company_id"): ("companies.company_id", "RESTRICT"),
    ("ion_skill_assessments", "experience_id"): ("ion_skill_experiences.experience_id", "CASCADE"),
    ("ion_skill_assessments", "engineer_id"): ("engineers.engineer_id", "RESTRICT"),
    ("ion_skill_assessments", "company_id"): ("companies.company_id", "RESTRICT"),
    ("ion_skill_assessments", "tool_id"): ("ion_skill_tools.tool_id", "RESTRICT"),
    ("bulk_uploads", "company_id"): ("companies.company_id", "RESTRICT"),
    ("bulk_uploads", "uploaded_by"): ("users.user_id", "SET NULL"),
}


def _literal(node):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, (ast.List, ast.Tuple)):
        return [_literal(element) for element in node.elts]
    return None


def _files_by_tree():
    return [(path, ast.parse(path.read_text(encoding="utf-8"), filename=str(path))) for path in REVISION_FILES]


def _calls(tree, function_name, operation):
    function = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == function_name)
    return [
        node for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "op"
        and node.func.attr == operation
    ]


def _columns_and_fks(tree):
    columns = {}
    fks = {}
    for call in _calls(tree, "upgrade", "create_table"):
        table = _literal(call.args[0])
        for arg in call.args[1:]:
            if not (isinstance(arg, ast.Call) and isinstance(arg.func, ast.Attribute)) or arg.func.attr != "Column":
                continue
            column = _literal(arg.args[0])
            type_node = arg.args[1]
            type_name = type_node.func.attr if isinstance(type_node, ast.Call) and isinstance(type_node.func, ast.Attribute) else None
            length = None
            if isinstance(type_node, ast.Call):
                length = next((_literal(k.value) for k in type_node.keywords if k.arg in {"length", "precision"}), None)
            nullable = next((_literal(k.value) for k in arg.keywords if k.arg == "nullable"), None)
            columns[(table, column)] = (type_name, length, nullable)
            for child in ast.walk(arg):
                if isinstance(child, ast.Call) and isinstance(child.func, ast.Attribute) and child.func.attr == "ForeignKey":
                    target = _literal(child.args[0])
                    action = next((_literal(k.value) for k in child.keywords if k.arg == "ondelete"), None) or "NO ACTION"
                    fks[(table, column)] = (target, action)
    for call in _calls(tree, "upgrade", "create_foreign_key"):
        name, source, target = (_literal(call.args[i]) for i in range(3))
        local = _literal(call.args[3])
        remote = _literal(call.args[4])
        action = next((_literal(k.value) for k in call.keywords if k.arg == "ondelete"), None) or "NO ACTION"
        fks[(source, local[0])] = (f"{target}.{remote[0]}", action)
    return columns, fks


class FreshRdsSchemaMigrationTests(unittest.TestCase):
    def test_revision_chain_and_single_head(self):
        revisions = []
        for path, tree in _files_by_tree():
            values = {
                node.target.id: _literal(node.value)
                for node in tree.body
                if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name)
            }
            revisions.append((values["revision"], values["down_revision"]))
        self.assertEqual(revisions, EXPECTED_CHAIN)
        self.assertEqual(len({revision for revision, _ in revisions}), 6)

        try:
            from alembic.config import Config
            from alembic.script import ScriptDirectory
        except ImportError as exc:
            self.skipTest(f"Alembic unavailable in this environment: {exc}")
        config = Config(str(ROOT / "backend" / "alembic_fresh_rds.ini"))
        scripts = ScriptDirectory.from_config(config)
        self.assertEqual(scripts.get_heads(), ["f5_integrity"])
        self.assertEqual(scripts.get_bases(), ["f0_core"])

    def test_all_registered_tables_are_created_once(self):
        created = []
        for _, tree in _files_by_tree():
            created.extend(_literal(call.args[0]) for call in _calls(tree, "upgrade", "create_table"))
        self.assertEqual(set(created), EXPECTED_TABLES)
        self.assertEqual(len(created), 23)
        self.assertEqual(len(created), len(set(created)))

    def test_approved_relationships_and_no_new_fk_policy(self):
        all_fks = {}
        for _, tree in _files_by_tree():
            _, fks = _columns_and_fks(tree)
            all_fks.update(fks)
        self.assertEqual(set(all_fks), set(APPROVED_FK))
        self.assertEqual(all_fks, APPROVED_FK)
        self.assertTrue(NO_NEW_FK.isdisjoint(all_fks))

    def test_columns_and_approved_integrity_objects(self):
        columns = {}
        source = ""
        for path, tree in _files_by_tree():
            columns.update(_columns_and_fks(tree)[0])
            source += path.read_text(encoding="utf-8")
        self.assertEqual(columns[("engineers", "level")], ("String", 100, True))
        self.assertEqual(columns[("audit_logs", "old_values")], ("JSON", None, True))
        self.assertEqual(columns[("audit_logs", "new_values")], ("JSON", None, True))
        self.assertEqual(columns[("bulk_uploads", "uploaded_by")], ("UUID", None, True))
        self.assertEqual(columns[("users", "engineer_id")], ("UUID", None, True))
        self.assertIn("ion_skill_assessments_level_check", source)
        self.assertIn("ion_skill_assessments_unique_tool_per_experience", source)
        self.assertNotIn("lower(", source)
        self.assertNotIn("ix_users_username", source)
        self.assertNotIn("general_delete_requests", source)

    def test_no_data_mutation_or_application_imports(self):
        source = "\n".join(path.read_text(encoding="utf-8") for path in REVISION_FILES)
        self.assertNotRegex(source.upper(), r"\b(INSERT|UPDATE|DELETE)\b")
        self.assertNotIn("app.main", source)
        self.assertNotIn("Base.metadata", source)
        self.assertNotIn("create_all", source)

    def test_downgrades_remove_owned_objects_in_reverse_order(self):
        for _, tree in _files_by_tree():
            upgrades = [_literal(call.args[0]) for call in _calls(tree, "upgrade", "create_table")]
            downgrades = [_literal(call.args[0]) for call in _calls(tree, "downgrade", "drop_table")]
            self.assertEqual(downgrades, list(reversed(upgrades)))
        f5 = REVISION_FILES[-1].read_text(encoding="utf-8")
        self.assertIn('op.drop_constraint("fk_users_engineer_id_engineers", "users", type_="foreignkey")', f5)


if __name__ == "__main__":
    unittest.main()
