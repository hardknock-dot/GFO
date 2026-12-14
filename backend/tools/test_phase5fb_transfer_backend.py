"""Read-only unit tests for transfer workflow logic; no database connection is used."""

import os
import sys
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import pytest
from fastapi import HTTPException

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "phase5fb-test-only")

from app.models.company_site import CompanySite
from app.models.engineer import Engineer
from app.models.engineer_site_transfer_request import EngineerSiteTransferRequest
from app.routers.engineer_site_transfer_requests import router
from app.schemas.engineer_site_transfer_request import EngineerSiteTransferRequestCreate
from app.services import engineer_site_transfer_service as service


def _user(role="Manager"):
    return SimpleNamespace(user_id=uuid4(), role=role, company_id=uuid4(), engineer_id=None)


class _Scalar:
    def __init__(self, value):
        self.value = value

    def scalar_one_or_none(self):
        return self.value

    def all(self):
        return []


class _CreateDb:
    def __init__(self, engineer, company, source, destination, requester):
        self.rows = {(
            Engineer, engineer.engineer_id): engineer, (CompanySite, source.site_id): source,
            (CompanySite, destination.site_id): destination, (requester.__class__, requester.user_id): requester,
        }
        self.added = None

    def get(self, model, key):
        if model is Engineer:
            return self.rows.get((Engineer, key))
        if model is CompanySite:
            return self.rows.get((CompanySite, key))
        return None

    def scalar(self, statement):
        return None

    def add(self, value):
        self.added = value

    def commit(self):
        return None

    def refresh(self, value):
        return None


def _fixture():
    company_id = uuid4()
    source_id, destination_id = uuid4(), uuid4()
    engineer = SimpleNamespace(engineer_id=uuid4(), company_id=company_id, primary_site_id=source_id, engineer_name="Vishay Engineer", updated_at=None)
    company = SimpleNamespace(short_name="Vishay", company_name="Vishay Semiconductor")
    source = SimpleNamespace(site_id=source_id, company_id=company_id, is_active=True, site_code="VNL")
    destination = SimpleNamespace(site_id=destination_id, company_id=company_id, is_active=True, site_code="VSIG")
    requester = _user()
    return engineer, company, source, destination, requester


def test_transfer_routes_are_registered():
    paths = [route.path for route in router.routes]
    assert "/engineer-site-transfer-requests" in paths
    assert "/engineer-site-transfer-requests/{request_id}/approve" in paths
    assert "/engineer-site-transfer-requests/{request_id}/reject" in paths
    assert "/engineer-site-transfer-requests/{request_id}/cancel" in paths


def test_request_creation_leaves_primary_site_unchanged(monkeypatch):
    engineer, company, source, destination, requester = _fixture()
    db = _CreateDb(engineer, company, source, destination, requester)
    monkeypatch.setattr(service, "enforce_company_isolation", lambda *args, **kwargs: None)
    monkeypatch.setattr(service, "_is_vishay", lambda *args, **kwargs: True)
    monkeypatch.setattr(service, "require_site_access", lambda *args, **kwargs: None)
    monkeypatch.setattr(service, "log_audit", lambda *args, **kwargs: None)
    result = service.create_transfer_request(
        db, requester,
        EngineerSiteTransferRequestCreate(
            engineer_id=engineer.engineer_id,
            destination_site_id=destination.site_id,
            requested_effective_date="2027-01-15",
        ),
    )
    assert result.status == "PENDING"
    assert engineer.primary_site_id == source.site_id
    assert db.added.destination_site_id == destination.site_id


def test_request_creation_rejects_duplicate_pending(monkeypatch):
    engineer, company, source, destination, requester = _fixture()
    db = _CreateDb(engineer, company, source, destination, requester)
    monkeypatch.setattr(service, "enforce_company_isolation", lambda *args, **kwargs: None)
    monkeypatch.setattr(service, "_is_vishay", lambda *args, **kwargs: True)
    monkeypatch.setattr(service, "require_site_access", lambda *args, **kwargs: None)
    db.scalar = lambda statement: SimpleNamespace(status="PENDING")
    with pytest.raises(HTTPException) as exc:
        service.create_transfer_request(db, requester, EngineerSiteTransferRequestCreate(
            engineer_id=engineer.engineer_id, destination_site_id=destination.site_id, requested_effective_date="2027-01-15"
        ))
    assert exc.value.status_code == 409


def test_self_approval_is_rejected(monkeypatch):
    engineer, company, source, destination, requester = _fixture()
    request = SimpleNamespace(
        transfer_request_id=uuid4(), engineer_id=engineer.engineer_id, company_id=engineer.company_id,
        source_site_id=source.site_id, destination_site_id=destination.site_id,
        requested_by=requester.user_id, status="PENDING",
    )
    approver = SimpleNamespace(user_id=requester.user_id, role="Manager")
    monkeypatch.setattr(service, "_in_scope", lambda *args, **kwargs: True)
    class Db:
        def execute(self, statement): return _Scalar(request)
    with pytest.raises(HTTPException) as exc:
        service.approve_transfer_request(Db(), approver, request.transfer_request_id)
    assert exc.value.status_code == 403


def test_stale_source_site_is_rejected_before_approval(monkeypatch):
    engineer, company, source, destination, requester = _fixture()
    request = SimpleNamespace(
        transfer_request_id=uuid4(), engineer_id=engineer.engineer_id, company_id=engineer.company_id,
        source_site_id=source.site_id, destination_site_id=destination.site_id,
        requested_by=uuid4(), status="PENDING",
    )
    approver = _user()
    approver.company_id = engineer.company_id
    monkeypatch.setattr(service, "_in_scope", lambda *args, **kwargs: True)
    monkeypatch.setattr(service, "_is_vishay", lambda *args, **kwargs: True)
    class Db:
        def execute(self, statement):
            if not hasattr(self, "called"):
                self.called = True
                return _Scalar(request)
            engineer.primary_site_id = uuid4()
            return _Scalar(engineer)
    with pytest.raises(HTTPException) as exc:
        service.approve_transfer_request(Db(), approver, request.transfer_request_id)
    assert exc.value.status_code == 409


def test_approval_uses_row_locking_and_direct_vishay_updates_are_blocked():
    service_source = (BACKEND / "app" / "services" / "engineer_site_transfer_service.py").read_text()
    engineer_router_source = (BACKEND / "app" / "routers" / "engineers.py").read_text()
    engineer_service_source = (BACKEND / "app" / "services" / "engineer_service.py").read_text()
    assert "with_for_update" in service_source
    assert "Permanent Vishay primary-site changes require an approved transfer request." in engineer_router_source
    assert "Permanent Vishay primary-site changes require an approved transfer request." in engineer_service_source
