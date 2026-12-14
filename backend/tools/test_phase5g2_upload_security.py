"""Focused tests for upload preflight and generated-report ownership."""

import io
import json
import sys
import os
from pathlib import Path
from types import SimpleNamespace
from uuid import UUID, uuid4

import openpyxl
import pytest

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "phase5g2-test-only")

from app.models.company_site import CompanySite
from app.models.engineer import Engineer
from app.models.schedule import Schedule
from app.routers import upload


class FakeDb:
    def __init__(self, objects):
        self.objects = objects

    def get(self, model, key):
        return self.objects.get((model, key))

    def scalar(self, statement):
        return None


def workbook_bytes(headers, rows):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(headers)
    for row in rows:
        ws.append(row)
    stream = io.BytesIO()
    wb.save(stream)
    return stream.getvalue()


def test_valid_single_site_upload_preflight():
    company_id, site_id, engineer_id = uuid4(), uuid4(), uuid4()
    eng = SimpleNamespace(engineer_id=engineer_id, company_id=company_id, primary_site_id=site_id)
    site = SimpleNamespace(site_id=site_id, company_id=company_id, is_active=True)
    db = FakeDb({(Engineer, engineer_id): eng, (CompanySite, site_id): site})
    errors = upload.validate_vishay_upload_rows(
        db,
        workbook_bytes(["engineer_id", "site_id"], [[str(engineer_id), str(site_id)]]),
        company_id,
        "up-skills",
        [site_id],
    )
    assert errors == []


def test_unauthorized_engineer_and_site_references_are_rejected():
    company_id, allowed_site, denied_site, engineer_id = uuid4(), uuid4(), uuid4(), uuid4()
    eng = SimpleNamespace(engineer_id=engineer_id, company_id=company_id, primary_site_id=denied_site)
    site = SimpleNamespace(site_id=denied_site, company_id=company_id, is_active=True)
    db = FakeDb({(Engineer, engineer_id): eng, (CompanySite, denied_site): site})
    errors = upload.validate_vishay_upload_rows(
        db,
        workbook_bytes(["engineer_id", "site_id"], [[str(engineer_id), str(denied_site)]]),
        company_id,
        "up-skills",
        [allowed_site],
    )
    assert len(errors) >= 2
    assert all("not authorized" in item["error"] for item in errors)


def test_cross_company_and_invalid_schedule_references_are_rejected():
    company_id, other_company, site_id, engineer_id, schedule_id = uuid4(), uuid4(), uuid4(), uuid4(), uuid4()
    engineer = SimpleNamespace(engineer_id=engineer_id, company_id=other_company, primary_site_id=site_id)
    schedule = SimpleNamespace(schedule_id=schedule_id, engineer_id=engineer_id, site_id=site_id)
    db = FakeDb({(Engineer, engineer_id): engineer, (Schedule, schedule_id): schedule})
    errors = upload.validate_vishay_upload_rows(
        db,
        workbook_bytes(["engineer_id", "schedule_id"], [[str(engineer_id), str(schedule_id)]]),
        company_id,
        "up-performance",
        [site_id],
    )
    assert any(item["field"] == "engineer" for item in errors)
    assert any(item["field"] == "schedule" for item in errors)


def test_inactive_site_reference_is_rejected():
    company_id, site_id = uuid4(), uuid4()
    inactive = SimpleNamespace(site_id=site_id, company_id=company_id, is_active=False)
    db = FakeDb({(CompanySite, site_id): inactive})
    errors = upload.validate_vishay_upload_rows(
        db,
        workbook_bytes(["site_id"], [[str(site_id)]]),
        company_id,
        "up-schedule",
        [site_id],
    )
    assert any(item["field"] == "site_id" for item in errors)


def test_two_authorized_sites_are_allowed():
    company_id, site_a, site_b = uuid4(), uuid4(), uuid4()
    engineer_a, engineer_b = uuid4(), uuid4()
    objects = {
        (Engineer, engineer_a): SimpleNamespace(engineer_id=engineer_a, company_id=company_id, primary_site_id=site_a),
        (Engineer, engineer_b): SimpleNamespace(engineer_id=engineer_b, company_id=company_id, primary_site_id=site_b),
    }
    errors = upload.validate_vishay_upload_rows(
        FakeDb(objects),
        workbook_bytes(["engineer_id"], [[str(engineer_a)], [str(engineer_b)]]),
        company_id,
        "up-leave",
        [site_a, site_b],
    )
    assert errors == []


def report_setup(tmp_path, monkeypatch, owner_id, company_id, site_id):
    monkeypatch.setattr(upload, "TEMP_REPORTS_DIR", str(tmp_path))
    report_name = "validation_report_test.xlsx"
    (tmp_path / report_name).write_bytes(b"report")
    upload.register_report_ownership(report_name, owner_id, company_id, [site_id])
    monkeypatch.setattr(upload, "enforce_write_permission", lambda user: None)
    monkeypatch.setattr(upload, "enforce_company_isolation", lambda db, user, company: company)
    monkeypatch.setattr(upload, "is_vishay_company", lambda db, company: True)
    monkeypatch.setattr(upload, "get_authorized_vishay_site_ids", lambda db, user, companies: [site_id])
    return report_name


def test_authorized_report_download_and_owner_enforcement(tmp_path, monkeypatch):
    owner_id, other_id, company_id, site_id = uuid4(), uuid4(), uuid4(), uuid4()
    report_name = report_setup(tmp_path, monkeypatch, owner_id, company_id, site_id)
    owner = SimpleNamespace(user_id=owner_id, role="Manager")
    response = upload.download_report(report_name, db=object(), current_user=owner)
    assert response.path.endswith(report_name)
    with pytest.raises(upload.HTTPException) as exc:
        upload.download_report(report_name, db=object(), current_user=SimpleNamespace(user_id=other_id, role="Manager"))
    assert exc.value.status_code == 403


def test_report_site_scope_tampering_and_expiry_are_rejected(tmp_path, monkeypatch):
    owner_id, company_id, vnl, vsig = uuid4(), uuid4(), uuid4(), uuid4()
    report_name = report_setup(tmp_path, monkeypatch, owner_id, company_id, vsig)
    monkeypatch.setattr(upload, "get_authorized_vishay_site_ids", lambda db, user, companies: [vnl])
    with pytest.raises(upload.HTTPException) as exc:
        upload.download_report(report_name, db=object(), current_user=SimpleNamespace(user_id=owner_id, role="Manager"))
    assert exc.value.status_code == 403

    with pytest.raises(upload.HTTPException) as missing:
        upload.download_report("guessed.xlsx", db=object(), current_user=SimpleNamespace(user_id=owner_id, role="Manager"))
    assert missing.value.status_code == 404

    metadata_path = Path(upload._report_metadata_path(report_name))
    metadata = json.loads(metadata_path.read_text())
    metadata["expires_at"] = "2000-01-01T00:00:00+00:00"
    metadata_path.write_text(json.dumps(metadata))
    monkeypatch.setattr(upload, "get_authorized_vishay_site_ids", lambda db, user, companies: [vsig])
    with pytest.raises(upload.HTTPException) as expired:
        upload.download_report(report_name, db=object(), current_user=SimpleNamespace(user_id=owner_id, role="Manager"))
    assert expired.value.status_code == 404
    assert not (tmp_path / report_name).exists()


def test_security_preflight_happens_before_upload_creation():
    source = (BACKEND / "app" / "routers" / "upload.py").read_text(encoding="utf-8")
    assert source.index("validate_vishay_upload_rows(") < source.index("create_bulk_upload(")
