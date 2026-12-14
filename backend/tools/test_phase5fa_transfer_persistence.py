"""Isolated persistence checks for Phase 5F-A; no database connection is used."""

import os
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))
os.environ.setdefault("DATABASE_URL", "postgresql+psycopg://localhost/test")
os.environ.setdefault("JWT_SECRET_KEY", "phase5fa-test-only")

from sqlalchemy import CheckConstraint, ForeignKeyConstraint, UniqueConstraint

from app.database import Base
from app.models import EngineerSiteTransferRequest


def test_transfer_model_is_registered_in_metadata():
    table = Base.metadata.tables["engineer_site_transfer_requests"]
    assert table.primary_key.columns.keys() == ["transfer_request_id"]
    assert set(table.columns.keys()) == {
        "transfer_request_id", "engineer_id", "company_id", "source_site_id",
        "destination_site_id", "requested_effective_date", "requested_by",
        "requested_at", "status", "decided_by", "decision_timestamp",
        "decision_remarks", "created_at", "updated_at",
    }


def test_transfer_model_enforces_company_scoped_engineer_and_sites():
    table = EngineerSiteTransferRequest.__table__
    composite_targets = {
        tuple(fk.column_keys): tuple(element.target_fullname for element in fk.elements)
        for fk in table.constraints
        if isinstance(fk, ForeignKeyConstraint) and len(fk.column_keys) == 2
    }
    assert composite_targets[("company_id", "engineer_id")] == (
        "engineers.company_id", "engineers.engineer_id"
    )
    assert composite_targets[("company_id", "source_site_id")] == (
        "company_sites.company_id", "company_sites.site_id"
    )
    assert composite_targets[("company_id", "destination_site_id")] == (
        "company_sites.company_id", "company_sites.site_id"
    )


def test_transfer_model_has_status_and_distinct_site_checks():
    table = EngineerSiteTransferRequest.__table__
    checks = {constraint.name: str(constraint.sqltext) for constraint in table.constraints if isinstance(constraint, CheckConstraint)}
    assert "ck_transfer_requests_status" in checks
    assert "PENDING" in checks["ck_transfer_requests_status"]
    assert "ck_transfer_requests_distinct_sites" in checks
    assert "source_site_id <> destination_site_id" in checks["ck_transfer_requests_distinct_sites"]


def test_engineer_has_redundant_unique_key_required_by_composite_fk():
    table = Base.metadata.tables["engineers"]
    uniques = {constraint.name: tuple(constraint.columns.keys()) for constraint in table.constraints if isinstance(constraint, UniqueConstraint)}
    assert uniques["uq_engineers_company_engineer"] == ("company_id", "engineer_id")


def test_pending_request_index_is_partial_and_unique():
    table = EngineerSiteTransferRequest.__table__
    index = next(index for index in table.indexes if index.name == "uq_transfer_requests_pending_engineer")
    assert index.unique is True
    assert str(index.dialect_options["postgresql"]["where"]) == "status = 'PENDING'"


def test_fresh_rds_revision_is_review_only_and_anchored_to_current_head():
    migration = (BACKEND / "alembic_fresh_rds" / "versions" / "f6_engineer_site_transfer.py").read_text()
    assert 'revision: str = "f6_engineer_site_transfer"' in migration
    assert 'down_revision: Union[str, Sequence[str], None] = "f5_integrity"' in migration
    assert "def upgrade" in migration and "def downgrade" in migration
