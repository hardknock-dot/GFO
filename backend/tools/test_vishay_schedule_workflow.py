"""Read-only regression checks for Vishay schedule filtering and errors."""

import os
import sys
from pathlib import Path
from uuid import uuid4

from sqlalchemy.dialects import postgresql

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "schedule-test-only")

from app.services.schedule_service import get_schedules_paginated


class _EmptyRows:
    def all(self):
        return []


class _CapturingDb:
    def __init__(self):
        self.statements = []

    def scalar(self, statement):
        self.statements.append(statement)
        return 0

    def execute(self, statement):
        self.statements.append(statement)
        return _EmptyRows()


def test_schedule_listing_applies_site_filter_before_pagination():
    db = _CapturingDb()
    site_id = uuid4()
    get_schedules_paginated(db, company_id=uuid4(), site_id=site_id)
    sql = str(db.statements[0].compile(dialect=postgresql.dialect()))
    assert "schedules.site_id" in sql


def test_frontend_schedule_service_does_not_hide_backend_failures_as_empty_data():
    source = (Path(__file__).parents[2] / "src" / "services" / "schedule.ts").read_text(encoding="utf-8")
    assert "throw err;" in source
    assert "fallback query" not in source


def test_vishay_schedule_writes_require_a_site_on_create_and_update():
    engineer_router = (BACKEND / "app" / "routers" / "engineers.py").read_text()
    schedule_router = (BACKEND / "app" / "routers" / "schedules.py").read_text()
    assert "A Fab Location is required for Vishay schedules" in engineer_router
    assert "A Fab Location is required for Vishay schedules" in schedule_router
    assert "validate_schedule_site_access" in engineer_router
    assert "validate_schedule_site_access" in schedule_router
