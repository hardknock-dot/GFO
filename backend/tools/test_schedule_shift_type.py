"""Read-only checks for schedule shift-type integration."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def test_backend_uses_exact_shift_values_and_default():
    model = read("backend/app/models/schedule.py")
    schema = read("backend/app/schemas/schedule.py")
    service = read("backend/app/services/schedule_service.py")
    for value in ("GENERAL_SHIFT", "BACKEND_DAY_SHIFT", "BACKEND_NIGHT_SHIFT"):
        assert value in schema
    assert "shift_type" in model
    assert "server_default=text(\"'GENERAL_SHIFT'\")" in model
    assert "shift_type=schedule_data.shift_type or \"GENERAL_SHIFT\"" in service


def test_frontend_serializes_and_displays_shift_type():
    service = read("src/services/schedule.ts")
    schedule_page = read("src/pages/SchedulePage.tsx")
    profile_page = read("src/pages/EngineerProfilePage.tsx")
    for value in ("GENERAL_SHIFT", "BACKEND_DAY_SHIFT", "BACKEND_NIGHT_SHIFT"):
        assert value in service
    assert "shift_type" in service
    assert "getShiftTypeLabel" in schedule_page
    assert "getShiftTypeLabel" in profile_page
    assert 'label="Shift Type"' in schedule_page
    assert 'label="Shift Type"' in profile_page
