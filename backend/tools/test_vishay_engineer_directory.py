"""Read-only regression checks for the company-wide Vishay engineer directory."""

import os
import sys
from pathlib import Path
from uuid import uuid4

from sqlalchemy.dialects import postgresql

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "directory-test-only")

from app.services.engineer_service import get_engineers_paginated


class _EmptyResult:
    def all(self):
        return []


class _CapturingDb:
    def __init__(self):
        self.statements = []

    def scalar(self, statement):
        self.statements.append(statement)
        return 0

    def scalars(self, statement):
        self.statements.append(statement)
        return _EmptyResult()


def _query(include_unassigned: bool) -> str:
    db = _CapturingDb()
    get_engineers_paginated(
        db,
        company_id=uuid4(),
        accessible_site_ids=[uuid4()],
        vishay_company_ids=[uuid4()],
        include_unassigned_vishay=include_unassigned,
    )
    return str(db.statements[1].compile(dialect=postgresql.dialect()))


def test_company_wide_vishay_directory_includes_unassigned_engineers():
    assert "primary_site_id IS NULL" in _query(include_unassigned=True)


def test_site_scoped_vishay_directory_does_not_expand_to_unassigned_engineers():
    assert "primary_site_id IS NULL" not in _query(include_unassigned=False)


def test_frontend_engineer_query_uses_backend_site_filtering():
    source = (Path(__file__).parents[2] / "src" / "hooks" / "useEngineers.ts").read_text(encoding="utf-8")
    assert "select: (result)" not in source
    assert "selectedSiteId" in source
    assert "operational_site_id" in source
