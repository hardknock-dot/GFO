"""Prepare durable engineer permanent-site transfer requests.

This revision belongs to the fresh-RDS lineage only. It has not been applied
to any production database.
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op


revision: str = "f6_engineer_site_transfer"
down_revision: Union[str, Sequence[str], None] = "f5_integrity"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_unique_constraint(
        "uq_engineers_company_engineer",
        "engineers",
        ["company_id", "engineer_id"],
    )
    op.create_table(
        "engineer_site_transfer_requests",
        sa.Column("transfer_request_id", sa.UUID(), nullable=False),
        sa.Column(
            "engineer_id",
            sa.UUID(),
            nullable=False,
        ),
        sa.Column(
            "company_id",
            sa.UUID(),
            sa.ForeignKey("companies.company_id", name="fk_transfer_requests_company", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column("source_site_id", sa.UUID(), nullable=False),
        sa.Column("destination_site_id", sa.UUID(), nullable=False),
        sa.Column("requested_effective_date", sa.Date(), nullable=False),
        sa.Column(
            "requested_by",
            sa.UUID(),
            sa.ForeignKey("users.user_id", name="fk_transfer_requests_requested_by", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column("requested_at", sa.DateTime(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("decided_by", sa.UUID(), nullable=True),
        sa.Column("decision_timestamp", sa.DateTime(), nullable=True),
        sa.Column("decision_remarks", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("transfer_request_id", name="pk_engineer_site_transfer_requests"),
        sa.ForeignKeyConstraint(
            ["company_id", "engineer_id"],
            ["engineers.company_id", "engineers.engineer_id"],
            name="fk_transfer_requests_company_engineer",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["company_id", "source_site_id"],
            ["company_sites.company_id", "company_sites.site_id"],
            name="fk_transfer_requests_company_source_site",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["company_id", "destination_site_id"],
            ["company_sites.company_id", "company_sites.site_id"],
            name="fk_transfer_requests_company_destination_site",
            ondelete="RESTRICT",
        ),
        sa.ForeignKeyConstraint(
            ["decided_by"], ["users.user_id"],
            name="fk_transfer_requests_decided_by", ondelete="RESTRICT",
        ),
        sa.CheckConstraint(
            "source_site_id <> destination_site_id",
            name="ck_transfer_requests_distinct_sites",
        ),
        sa.CheckConstraint(
            "status IN ('PENDING', 'APPROVED', 'REJECTED', 'CANCELLED')",
            name="ck_transfer_requests_status",
        ),
    )
    op.create_index("ix_transfer_requests_engineer_id", "engineer_site_transfer_requests", ["engineer_id"])
    op.create_index("ix_transfer_requests_company_id", "engineer_site_transfer_requests", ["company_id"])
    op.create_index("ix_transfer_requests_status", "engineer_site_transfer_requests", ["status"])
    op.create_index("ix_transfer_requests_requested_at", "engineer_site_transfer_requests", ["requested_at"])
    op.create_index(
        "uq_transfer_requests_pending_engineer",
        "engineer_site_transfer_requests",
        ["engineer_id"],
        unique=True,
        postgresql_where=sa.text("status = 'PENDING'"),
    )


def downgrade() -> None:
    op.drop_index("uq_transfer_requests_pending_engineer", table_name="engineer_site_transfer_requests")
    op.drop_index("ix_transfer_requests_requested_at", table_name="engineer_site_transfer_requests")
    op.drop_index("ix_transfer_requests_status", table_name="engineer_site_transfer_requests")
    op.drop_index("ix_transfer_requests_company_id", table_name="engineer_site_transfer_requests")
    op.drop_index("ix_transfer_requests_engineer_id", table_name="engineer_site_transfer_requests")
    op.drop_table("engineer_site_transfer_requests")
    op.drop_constraint("uq_engineers_company_engineer", "engineers", type_="unique")
