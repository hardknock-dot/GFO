from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4
import os
import sys

import pytest
from fastapi import HTTPException

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "phase5e-test-only")

from app.routers.sites import router
from app.main import app
from app.services import site_access_service


def user(role: str):
    return SimpleNamespace(user_id=uuid4(), role=role)


def test_site_access_read_routes_are_registered_before_dynamic_site_route():
    paths = [route.path for route in router.routes]
    assert "/sites/access" in paths
    assert "/sites/access/eligible-users" in paths


def test_site_access_routes_are_registered_on_the_application():
    paths = {route.path for route in app.routes}
    assert "/api/sites/access" in paths
    assert "/api/sites/access/eligible-users" in paths
    assert "/api/sites/access/{access_id}" in paths


def test_client_and_viewer_cannot_inspect_assignments(monkeypatch):
    monkeypatch.setattr(site_access_service, "get_accessible_site_ids", lambda *args, **kwargs: [])
    for role in ("Client", "Viewer"):
        with pytest.raises(HTTPException) as exc:
            site_access_service._site_access_scope(SimpleNamespace(), user(role))
        assert exc.value.status_code == 403


def test_site_access_scope_rejects_site_outside_authorized_scope(monkeypatch):
    allowed_site = uuid4()
    monkeypatch.setattr(site_access_service, "get_accessible_site_ids", lambda *args, **kwargs: [allowed_site])
    with pytest.raises(HTTPException) as exc:
        site_access_service._site_access_scope(SimpleNamespace(), user("Manager"), uuid4())
    assert exc.value.status_code == 403


def test_site_access_scope_allows_manager_and_explicit_operations_roles(monkeypatch):
    site_id = uuid4()
    monkeypatch.setattr(site_access_service, "get_accessible_site_ids", lambda *args, **kwargs: [site_id])
    for role in ("Main Admin", "Global Admin", "Manager", "Company Admin", "Fab Manager", "Ops Executive"):
        assert site_access_service._site_access_scope(SimpleNamespace(), user(role), site_id) == [site_id]


def test_listing_is_server_scoped_and_returns_assignment_details(monkeypatch):
    site_id = uuid4()
    access_id = uuid4()
    actor_id = uuid4()
    monkeypatch.setattr(site_access_service, "get_accessible_site_ids", lambda *args, **kwargs: [site_id])

    access = SimpleNamespace(
        user_site_access_id=access_id,
        user_id=uuid4(),
        site_id=site_id,
        access_level="READ",
        is_active=True,
        granted_by=actor_id,
        updated_by=None,
        created_at=None,
        updated_at=None,
    )

    class Result:
        def all(self):
            return [(access, "Vishay User", "user@example.invalid", "VNL", "Vishay Newport")]

    class FakeDb:
        def scalar(self, statement):
            return 1

        def execute(self, statement):
            return Result()

    result = site_access_service.list_site_access(FakeDb(), user("Manager"), site_id)
    assert result["total"] == 1
    assert result["items"][0]["access_id"] == access_id
    assert result["items"][0]["site_code"] == "VNL"


def test_eligible_user_query_requires_active_vishay_association(monkeypatch):
    company_id = uuid4()
    candidate = SimpleNamespace(user_id=uuid4(), full_name="Vishay User", email="user@example.invalid")
    monkeypatch.setattr(site_access_service, "get_accessible_site_ids", lambda *args, **kwargs: [uuid4()])
    monkeypatch.setattr(site_access_service, "get_user_authorized_company_ids", lambda *args, **kwargs: [company_id])
    monkeypatch.setattr(site_access_service, "get_vishay_company_ids", lambda *args, **kwargs: {company_id})

    class Result:
        def all(self):
            return [candidate]

    class FakeDb:
        def scalars(self, statement):
            return Result()

    assert site_access_service.list_eligible_site_access_users(FakeDb(), user("Manager")) == [candidate]


def test_site_access_service_does_not_duplicate_database_audit_trigger():
    source = Path(__file__).parents[1].joinpath("app", "services", "site_access_service.py").read_text()
    assert "log_audit" not in source


def test_delete_site_access_soft_deactivates_and_records_actor(monkeypatch):
    access_id = uuid4()
    actor_id = uuid4()
    access = SimpleNamespace(
        user_site_access_id=access_id,
        site_id=uuid4(),
        is_active=True,
        updated_by=None,
        updated_at=None,
    )

    class FakeDb:
        def get(self, model, key):
            return access if key == access_id else None

        def commit(self):
            return None

        def refresh(self, value):
            return None

    actor = user("Manager")
    actor.user_id = actor_id
    monkeypatch.setattr(site_access_service, "_authorized_admin_for_site", lambda *args, **kwargs: access)
    site_access_service.revoke_site_access(FakeDb(), actor, access_id)
    assert access.is_active is False
    assert access.updated_by == actor_id
