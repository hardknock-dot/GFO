"""Isolated metadata checks for Phase 5A Vishay ORM alignment."""

import os
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))

# Importing the model registry creates an engine but does not connect to it.
os.environ["DATABASE_URL"] = "postgresql+psycopg://localhost/test"
os.environ["JWT_SECRET_KEY"] = "phase5a-test-only"

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKeyConstraint, Integer, String
from sqlalchemy import UUID as SQLAlchemyUUID
from sqlalchemy.orm import configure_mappers

from app.database import Base
from app.models import CompanySite, Engineer, FabWaferCapability, Schedule, UserSiteAccess


def test_phase5a_models_import_and_register_tables():
    assert CompanySite.__tablename__ == "company_sites"
    assert FabWaferCapability.__tablename__ == "fab_wafer_capabilities"
    assert UserSiteAccess.__tablename__ == "user_site_access"
    assert {"company_sites", "fab_wafer_capabilities", "user_site_access"} <= set(Base.metadata.tables)


def test_phase5a_columns_use_expected_types_and_nullability():
    company_sites = Base.metadata.tables["company_sites"]
    capabilities = Base.metadata.tables["fab_wafer_capabilities"]
    access = Base.metadata.tables["user_site_access"]
    engineers = Base.metadata.tables["engineers"]
    schedules = Base.metadata.tables["schedules"]

    assert set(company_sites.c.keys()) == {
        "site_id", "company_id", "site_code", "site_name", "country", "city",
        "is_active", "created_at", "updated_at",
    }
    assert set(access.c.keys()) == {
        "user_site_access_id", "user_id", "site_id", "access_level", "is_active",
        "granted_by", "updated_by", "created_at", "updated_at",
    }

    assert isinstance(company_sites.c.site_id.type, SQLAlchemyUUID)
    assert isinstance(company_sites.c.company_id.type, SQLAlchemyUUID)
    assert isinstance(company_sites.c.site_code.type, String)
    assert company_sites.c.site_code.type.length == 30
    assert company_sites.c.site_name.type.length == 150
    assert company_sites.c.country.type.length == 100
    assert company_sites.c.city.type.length == 150
    assert isinstance(company_sites.c.is_active.type, Boolean)
    assert isinstance(company_sites.c.created_at.type, DateTime)
    assert isinstance(company_sites.c.updated_at.type, DateTime)
    assert company_sites.c.country.nullable is False
    assert company_sites.c.city.nullable is True
    assert company_sites.c.company_id.nullable is False
    assert company_sites.c.is_active.server_default is not None
    assert str(company_sites.c.is_active.server_default.arg) == "TRUE"
    assert company_sites.c.created_at.server_default is not None
    assert company_sites.c.updated_at.server_default is not None

    assert isinstance(capabilities.c.capability_id.type, SQLAlchemyUUID)
    assert isinstance(capabilities.c.site_id.type, SQLAlchemyUUID)
    assert isinstance(capabilities.c.wafer_size_mm.type, Integer)
    assert capabilities.c.site_id.nullable is False
    assert capabilities.c.wafer_size_mm.nullable is False
    assert set(capabilities.c.keys()) == {
        "capability_id", "site_id", "wafer_size_mm", "created_at"
    }

    assert isinstance(access.c.user_site_access_id.type, SQLAlchemyUUID)
    assert isinstance(access.c.user_id.type, SQLAlchemyUUID)
    assert isinstance(access.c.site_id.type, SQLAlchemyUUID)
    assert isinstance(access.c.is_active.type, Boolean)
    assert isinstance(access.c.created_at.type, DateTime)
    assert isinstance(access.c.updated_at.type, DateTime)
    assert access.c.access_level.nullable is False
    assert access.c.granted_by.nullable is False
    assert access.c.updated_by.nullable is True

    assert isinstance(engineers.c.primary_site_id.type, SQLAlchemyUUID)
    assert engineers.c.primary_site_id.nullable is True
    assert isinstance(schedules.c.site_id.type, SQLAlchemyUUID)
    assert schedules.c.site_id.nullable is True
    assert isinstance(schedules.c.wafer_size.type, Integer)
    assert schedules.c.wafer_size.nullable is True


def test_phase5a_constraints_and_relationships_are_registered():
    configure_mappers()

    company_sites = Base.metadata.tables["company_sites"]
    capabilities = Base.metadata.tables["fab_wafer_capabilities"]
    access = Base.metadata.tables["user_site_access"]

    assert {"uq_company_sites_company_code", "uq_company_sites_company_site"} <= {
        c.name for c in company_sites.constraints
    }
    assert {"uq_fab_wafer_capabilities_site_size", "ck_fab_wafer_capabilities_wafer_size"} <= {
        c.name for c in capabilities.constraints
    }
    assert {"uq_user_site_access", "ck_user_site_access_level"} <= {
        c.name for c in access.constraints
    }

    assert not {"is_active", "updated_at", "wafer_size"} & set(capabilities.c.keys())

    access_fks = {
        (element.parent.name, element.constraint.ondelete)
        for fk in access.foreign_key_constraints
        for element in fk.elements
    }
    assert access_fks == {
        ("user_id", "RESTRICT"),
        ("site_id", "RESTRICT"),
        ("granted_by", "RESTRICT"),
        ("updated_by", "RESTRICT"),
    }

    engineer_fks = list(Base.metadata.tables["engineers"].foreign_key_constraints)
    primary_site_fk = next(
        fk for fk in engineer_fks
        if {column.name for column in fk.columns} == {"company_id", "primary_site_id"}
    )
    assert isinstance(primary_site_fk, ForeignKeyConstraint)
    assert [column.name for column in primary_site_fk.columns] == ["company_id", "primary_site_id"]
    assert [element.target_fullname for element in primary_site_fk.elements] == [
        "company_sites.company_id", "company_sites.site_id"
    ]

    assert "primary_site" in Engineer.__mapper__.relationships
    assert "site" in Schedule.__mapper__.relationships
    assert "site" in FabWaferCapability.__mapper__.relationships
    assert "site" in UserSiteAccess.__mapper__.relationships

    capability_checks = [c for c in capabilities.constraints if isinstance(c, CheckConstraint)]
    assert [str(c.sqltext) for c in capability_checks] == ["wafer_size_mm IN (200, 300)"]


def test_existing_schedule_free_text_fields_are_preserved():
    schedules = Base.metadata.tables["schedules"]

    assert {"fab_site", "fab_city", "country"} <= set(schedules.c.keys())
    assert "engineer_site_assignments" not in Base.metadata.tables
