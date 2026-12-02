"""Static check for database mutations at application startup.

This checker reads and parses main.py. It deliberately does not import the
application or any backend module, so it cannot open a database connection.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
MAIN = ROOT / "backend" / "app" / "main.py"

MUTATING_CALLS = {
    "begin",
    "commit",
    "connect",
    "create_all",
    "execute",
}
SQL_MUTATION = re.compile(
    r"\b(?:ALTER\s+TABLE|CREATE\s+(?:INDEX|TABLE)|UPDATE\s+|DELETE\s+FROM|"
    r"DROP\s+CONSTRAINT|ADD\s+CONSTRAINT)\b",
    re.IGNORECASE,
)


def _terminal_name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def _module_level_nodes(tree: ast.Module):
    """Yield module-level statements, including control-flow bodies.

    Function and class bodies are intentionally excluded because their database
    operations occur at request/runtime invocation, not module import.
    """

    def visit(node: ast.AST):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            return
        yield node
        for child in ast.iter_child_nodes(node):
            yield from visit(child)

    for statement in tree.body:
        yield from visit(statement)


def main() -> int:
    source = MAIN.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(MAIN))
    findings: list[str] = []

    for node in _module_level_nodes(tree):
        if isinstance(node, ast.Call):
            name = _terminal_name(node.func)
            if name in MUTATING_CALLS:
                findings.append(f"line {node.lineno}: module-level call to {name}()")
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            if SQL_MUTATION.search(node.value):
                findings.append(f"line {node.lineno}: module-level mutation SQL literal")

    imports = {
        alias.name
        for node in tree.body
        if isinstance(node, ast.ImportFrom)
        for alias in node.names
    }
    if "text" in imports:
        findings.append("module-level import of sqlalchemy.text")

    for node in tree.body:
        if isinstance(node, ast.ImportFrom) and node.module == "app.database":
            names = {alias.name for alias in node.names}
            unexpected = names & {"Base", "engine"}
            if unexpected:
                findings.append(
                    "module-level import of app.database mutation dependency: "
                    + ", ".join(sorted(unexpected))
                )

    if findings:
        print("Startup side-effect check failed:")
        for finding in findings:
            print(f"- {finding}")
        return 1

    print(f"Startup side-effect check passed: {MAIN} has no module-level database mutations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
