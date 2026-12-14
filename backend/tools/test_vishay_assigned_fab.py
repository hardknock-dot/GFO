"""Static, read-only checks for Vishay assigned-fab integration."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def test_engineer_schema_reuses_primary_site_id():
    schema = read("backend/app/schemas/engineer.py")
    model = read("backend/app/models/engineer.py")
    assert "primary_site_id: UUID | None = None" in schema
    assert '"company_id", "primary_site_id"' in model
    assert "assigned_site_code" in schema


def test_vishay_creation_requires_server_validated_site():
    router = read("backend/app/routers/engineers.py")
    service = read("backend/app/services/engineer_service.py")
    assert "An assigned fab is required for new Vishay engineers" in router
    assert "validate_primary_site_change(" in router
    assert "An assigned fab is required for new Vishay engineers" in service


def test_directory_sends_assigned_fab_and_supports_unassigned_filter():
    page = read("src/pages/EngineersPage.tsx")
    service = read("src/services/engineers.ts")
    assert "Assigned Fab" in page
    assert "Unassigned" in page
    assert "primary_site_id" in page
    assert "primary_site_unassigned" in page
    assert "assigned_site_code" in service


def test_non_vishay_creation_path_remains_conditional():
    page = read("src/pages/EngineersPage.tsx")
    assert "{isVishay && (" in page
    assert "primarySiteId: isVishay ? formData.primarySiteId : undefined" in page
