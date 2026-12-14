"""Isolated Phase 5C authorization checks; no database connection is used."""

import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from uuid import uuid4

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))

import os

os.environ["DATABASE_URL"] = "postgresql+psycopg://localhost/test"
os.environ["JWT_SECRET_KEY"] = "phase5c-test-only"

from app.services.auth_service import get_accessible_site_ids


class _ScalarResult:
    def __init__(self, values):
        self._values = values

    def all(self):
        return list(self._values)


class _FakeDb:
    def __init__(self, *scalar_results):
        self._scalar_results = list(scalar_results)

    def scalars(self, _statement):
        return _ScalarResult(self._scalar_results.pop(0))


def _user(role):
    return SimpleNamespace(user_id=uuid4(), role=role, company_id=uuid4(), is_active=True)


def test_manager_gets_all_active_vishay_sites_without_site_rows():
    first = uuid4()
    second = uuid4()
    user = _user("Manager")
    db = _FakeDb(
        [
            SimpleNamespace(site_id=first, company_id=uuid4(), is_active=True),
            SimpleNamespace(site_id=second, company_id=uuid4(), is_active=True),
        ]
    )
    with patch("app.services.auth_service.get_user_authorized_company_ids", return_value=[uuid4()]), \
         patch("app.services.auth_service.get_vishay_company_ids", return_value={uuid4()}):
        assert set(get_accessible_site_ids(db, user)) == {first, second}


def test_explicit_access_requires_active_write_row_for_write_scope():
    site_id = uuid4()
    user = _user("Ops Executive")
    db = _FakeDb(
        [SimpleNamespace(site_id=site_id, company_id=uuid4(), is_active=True)],
        [
            SimpleNamespace(user_id=user.user_id, site_id=site_id, is_active=False, access_level="WRITE"),
            SimpleNamespace(user_id=user.user_id, site_id=site_id, is_active=True, access_level="READ"),
        ],
    )
    with patch("app.services.auth_service.get_user_authorized_company_ids", return_value=[uuid4()]), \
         patch("app.services.auth_service.get_vishay_company_ids", return_value={uuid4()}):
        assert get_accessible_site_ids(db, user, required_level="WRITE") == []


def test_client_and_viewer_are_read_only_company_wide_for_vishay():
    site_id = uuid4()
    for role in ("Client", "Viewer"):
        user = _user(role)
        db = _FakeDb([SimpleNamespace(site_id=site_id, company_id=uuid4(), is_active=True)])
        with patch("app.services.auth_service.get_user_authorized_company_ids", return_value=[uuid4()]), \
             patch("app.services.auth_service.get_vishay_company_ids", return_value={uuid4()}):
            assert get_accessible_site_ids(db, user, required_level="READ") == [site_id]
