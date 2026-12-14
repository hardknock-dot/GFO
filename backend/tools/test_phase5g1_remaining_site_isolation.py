"""Focused source/metadata regression checks for Phase 5G.1."""

from pathlib import Path


BACKEND = Path(__file__).resolve().parents[1]


def read(rel: str) -> str:
    return (BACKEND / rel).read_text(encoding="utf-8")


def test_engineer_and_schedule_record_guards_cover_remaining_detail_mutations():
    auth = read("app/services/auth_service.py")
    for helper in (
        "get_skill_and_verify",
        "get_visa_and_verify",
        "get_leave_and_verify",
        "get_travel_and_verify",
        "get_performance_and_verify",
        "get_missed_schedule_and_verify",
    ):
        start = auth.index(f"def {helper}")
        end = auth.find("\ndef ", start + 5)
        body = auth[start:] if end == -1 else auth[start:end]
        assert "enforce_record_site_access" in body


def test_remaining_list_and_aggregate_layers_use_site_scope():
    for rel in (
        "app/services/skill_service.py",
        "app/services/visa_service.py",
        "app/services/travel_service.py",
        "app/services/performance_service.py",
        "app/services/leave_service.py",
        "app/services/missed_schedule_service.py",
        "app/services/deployment_diary_service.py",
        "app/services/weekly_review_service.py",
        "app/services/client_service.py",
        "app/services/engineer_matching.py",
        "app/services/engineer_service.py",
    ):
        source = read(rel)
        assert "site" in source.lower(), rel


def test_sensitive_router_paths_resolve_authoritative_scope_or_write_guard():
    checks = {
        "app/routers/skills.py": "get_authorized_vishay_site_ids",
        "app/routers/visa.py": "get_authorized_vishay_site_ids",
        "app/routers/travel.py": "get_authorized_vishay_site_ids",
        "app/routers/performance.py": "get_authorized_vishay_site_ids",
        "app/routers/leave.py": "get_authorized_vishay_site_ids",
        "app/routers/missed_schedule.py": "get_authorized_vishay_site_ids",
        "app/routers/deployment_diary.py": "get_authorized_vishay_site_ids",
        "app/routers/weekly_review.py": "get_authorized_vishay_site_ids",
        "app/routers/engineers.py": "get_authorized_vishay_site_ids",
        "app/routers/upload.py": "required_level=\"WRITE\"",
    }
    for rel, marker in checks.items():
        assert marker in read(rel), rel


def test_admin_restrictions_remain_explicit():
    admin = read("app/routers/admin.py")
    assert "is_main_admin" in admin
    assert "export_engineer_credentials" in admin
