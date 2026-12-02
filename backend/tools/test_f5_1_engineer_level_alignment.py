"""Static regression check for the approved engineer-level schema contract."""

import ast
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "backend" / "app" / "models" / "engineer.py"
MIGRATION = ROOT / "backend" / "alembic_fresh_rds" / "versions" / "f2_operational.py"


def _string_length(path: Path, field_name: str):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if not isinstance(node, ast.AnnAssign) or not isinstance(node.target, ast.Name):
            continue
        if node.target.id != field_name or not isinstance(node.value, ast.Call):
            continue
        mapped_column = node.value
        if not isinstance(mapped_column.func, ast.Name) or mapped_column.func.id != "mapped_column":
            continue
        type_call = mapped_column.args[0]
        if not isinstance(type_call, ast.Call) or not isinstance(type_call.func, ast.Name):
            continue
        if type_call.func.id != "String":
            continue
        return next(
            (argument.value for argument in type_call.args if isinstance(argument, ast.Constant)),
            None,
        )
    return None


def _migration_level_length(path: Path):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
            continue
        if node.func.attr != "Column" or not node.args or not isinstance(node.args[0], ast.Constant):
            continue
        if node.args[0].value != "level":
            continue
        type_call = node.args[1]
        return next(
            (keyword.value.value for keyword in type_call.keywords
             if keyword.arg == "length" and isinstance(keyword.value, ast.Constant)),
            None,
        )
    return None


class EngineerLevelAlignmentTests(unittest.TestCase):
    def test_model_and_fresh_migration_use_nullable_varchar_100(self):
        self.assertEqual(_string_length(MODEL, "level"), 100)
        self.assertEqual(_migration_level_length(MIGRATION), 100)
        source = MODEL.read_text(encoding="utf-8")
        self.assertIn("String(100), nullable=True", source)
        self.assertNotIn("level: Mapped[Optional[str]] = mapped_column(String(20)", source)

    def test_model_has_no_level_enum_or_check_constraint(self):
        source = MODEL.read_text(encoding="utf-8")
        self.assertNotIn("Enum", source)
        self.assertNotIn("CheckConstraint", source)


if __name__ == "__main__":
    unittest.main()
