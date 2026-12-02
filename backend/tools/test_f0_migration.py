"""Offline static checks for the fresh-RDS F0 revision.

This test parses the migration source only. It does not import the application,
invoke Alembic, create a database engine, or contact a database.
"""

import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
F0 = ROOT / "backend" / "alembic_fresh_rds" / "versions" / "f0_core_fresh_schema.py"


def _tree() -> ast.Module:
    return ast.parse(F0.read_text(encoding="utf-8"), filename=str(F0))


def _calls(tree: ast.AST, function_name: str, operation: str):
    function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == function_name
    )
    return [
        node for node in ast.walk(function)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and isinstance(node.func.value, ast.Name)
        and node.func.value.id == "op"
        and node.func.attr == operation
    ]


def _literal(value):
    return value.value if isinstance(value, ast.Constant) else None


def _columns(tree: ast.Module):
    result = {}
    for call in _calls(tree, "upgrade", "create_table"):
        table = _literal(call.args[0])
        columns = {}
        for arg in call.args[1:]:
            if not isinstance(arg, ast.Call) or not isinstance(arg.func, ast.Attribute):
                continue
            if arg.func.attr != "Column" or not arg.args:
                continue
            name = _literal(arg.args[0])
            type_node = arg.args[1] if len(arg.args) > 1 else None
            type_name = type_node.func.attr if isinstance(type_node, ast.Call) and isinstance(type_node.func, ast.Attribute) else None
            length = None
            if isinstance(type_node, ast.Call):
                length = next((_literal(k.value) for k in type_node.keywords if k.arg == "length"), None)
            nullable = next((_literal(k.value) for k in arg.keywords if k.arg == "nullable"), None)
            foreign_keys = [
                child for child in ast.walk(arg)
                if isinstance(child, ast.Call)
                and isinstance(child.func, ast.Attribute)
                and child.func.attr == "ForeignKey"
            ]
            fk = None
            if foreign_keys:
                fk_call = foreign_keys[0]
                fk = (
                    _literal(fk_call.args[0]) if fk_call.args else None,
                    next((_literal(k.value) for k in fk_call.keywords if k.arg == "ondelete"), None),
                )
            columns[name] = (type_name, length, nullable, fk)
        result[table] = columns
    return result


class F0MigrationTests(unittest.TestCase):
    def test_root_identity_and_scope(self):
        source = F0.read_text(encoding="utf-8")
        tree = _tree()
        assignments = {
            node.target.id: _literal(node.value)
            for node in tree.body
            if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name)
        }
        self.assertEqual(assignments["revision"], "f0_core")
        self.assertIsNone(assignments["down_revision"])
        self.assertIn('branch_labels: Union[str, Sequence[str], None] = ("fresh_rds",)', source)
        self.assertNotIn("app.", source)
        self.assertNotIn("Base", source)
        self.assertNotIn("create_all", source)

    def test_only_companies_and_users_are_created(self):
        tables = [_literal(call.args[0]) for call in _calls(_tree(), "upgrade", "create_table")]
        self.assertEqual(tables, ["companies", "users"])

    def test_model_columns_and_approved_constraints(self):
        columns = _columns(_tree())
        self.assertEqual(set(columns), {"companies", "users"})
        self.assertEqual(
            set(columns["companies"]),
            {"company_id", "company_name", "short_name", "logo", "is_active", "created_at", "updated_at"},
        )
        self.assertEqual(
            set(columns["users"]),
            {
                "user_id", "company_id", "engineer_id", "full_name", "email", "username",
                "password_hash", "goes_by", "avatar_url", "role", "is_active",
                "must_change_password", "temp_password_expires_at", "last_login",
                "created_at", "updated_at",
            },
        )
        self.assertEqual(columns["companies"]["company_id"], ("UUID", None, False, None))
        self.assertEqual(columns["companies"]["company_name"], ("String", None, False, None))
        self.assertEqual(columns["users"]["full_name"], ("String", 150, False, None))
        self.assertEqual(columns["users"]["email"], ("String", 150, False, None))
        self.assertEqual(columns["users"]["username"], ("String", 100, True, None))
        self.assertEqual(columns["users"]["company_id"][3], ("companies.company_id", "SET NULL"))
        self.assertEqual(columns["users"]["engineer_id"][3], None)

    def test_deferred_username_index_and_unapproved_checks_are_absent(self):
        tree = _tree()
        self.assertEqual(_calls(tree, "upgrade", "create_index"), [])
        source = F0.read_text(encoding="utf-8")
        self.assertNotIn("ix_users_username", source)
        self.assertNotIn("Index(", source)
        self.assertNotIn("CheckConstraint", source)
        self.assertIn('sa.UniqueConstraint("email", name="uq_users_email")', source)

    def test_upgrade_downgrade_are_symmetric_and_dependency_safe(self):
        tree = _tree()
        created = [_literal(call.args[0]) for call in _calls(tree, "upgrade", "create_table")]
        dropped = [_literal(call.args[0]) for call in _calls(tree, "downgrade", "drop_table")]
        self.assertEqual(created, ["companies", "users"])
        self.assertEqual(dropped, ["users", "companies"])
        source = F0.read_text(encoding="utf-8")
        self.assertNotIn("INSERT ", source.upper())
        self.assertNotIn("UPDATE ", source.upper())
        self.assertNotIn("DELETE ", source.upper())


if __name__ == "__main__":
    unittest.main()
