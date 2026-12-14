"""Static/metadata checks for Phase 5G aggregate site isolation."""

import os
import sys
from pathlib import Path
from uuid import uuid4

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "phase5g-test-only")

from sqlalchemy import select

from app.models.engineer import Engineer
from app.models.schedule import Schedule
from app.services.report_service import apply_site_filter


def test_engineer_scope_predicate_is_company_aware_and_site_aware():
    statement = apply_site_filter(select(Engineer), [uuid4()], {uuid4()})
    sql = str(statement)
    assert "primary_site_id" in sql
    assert "company_id" in sql


def test_schedule_scope_predicate_uses_schedule_site():
    statement = apply_site_filter(select(Schedule).join(Engineer, Schedule.engineer_id == Engineer.engineer_id), [uuid4()], {uuid4()}, Schedule.site_id)
    sql = str(statement)
    assert "site_id" in sql
    assert "company_id" in sql


def test_aggregate_and_export_layers_accept_site_scope():
    dashboard = (BACKEND / "app" / "services" / "dashboard_service.py").read_text()
    operational = (BACKEND / "app" / "services" / "operational_service.py").read_text()
    reports = (BACKEND / "app" / "services" / "report_service.py").read_text()
    assert "site_ids" in dashboard
    assert "site_ids" in operational
    assert "site_ids" in reports
    assert "export_report_csv" in reports


def test_frontend_filters_are_not_the_only_vishay_scope():
    auth = (BACKEND / "app" / "services" / "auth_service.py").read_text()
    dashboard_router = (BACKEND / "app" / "routers" / "dashboard.py").read_text()
    report_router = (BACKEND / "app" / "routers" / "reports.py").read_text()
    operational_router = (BACKEND / "app" / "routers" / "operational.py").read_text()
    assert "get_authorized_vishay_site_ids" in auth
    assert "get_authorized_vishay_site_ids" in dashboard_router
    assert "get_authorized_vishay_site_ids" in report_router
    assert "get_authorized_vishay_site_ids" in operational_router
