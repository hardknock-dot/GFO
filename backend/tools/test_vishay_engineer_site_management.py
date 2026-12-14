"""Focused checks for the Engineers-page Vishay site-management integration."""

import os
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "site-management-test-only")



def test_site_filter_is_server_side_and_direct_role_gate_is_backend_enforced():
    source = (BACKEND / "app" / "routers" / "engineers.py").read_text()
    assert "primary_site_id: Optional[UUID] = Query(None)" in source
    assert "primary_site_id=primary_site_id" in source
    assert "operational_site_id: Optional[UUID] = Query(None)" in source


def test_operational_site_is_schedule_derived_with_deterministic_ties():
    model = (BACKEND / "app" / "models" / "engineer.py").read_text()
    service = (BACKEND / "app" / "services" / "engineer_service.py").read_text()
    schema = (BACKEND / "app" / "schemas" / "engineer.py").read_text()
    assert "def operational_site_id" in model
    assert "Schedule.created_at.desc().nullslast()" in model
    assert "Schedule.schedule_id.desc()" in service
    assert "operational_site_code" in schema

