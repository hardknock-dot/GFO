"""Create fresh-RDS membership and company settings tables."""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "f1_tenant_settings"
down_revision: Union[str, Sequence[str], None] = "f0_core"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "user_companies",
        sa.Column("user_company_id", sa.UUID(), nullable=False),
        sa.Column(
            "user_id", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "company_id", sa.UUID(),
            sa.ForeignKey("companies.company_id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("user_company_id", name="pk_user_companies"),
        sa.UniqueConstraint("user_id", "company_id", name="uq_user_company"),
    )
    op.create_index("ix_user_companies_user_id", "user_companies", ["user_id"])
    op.create_index("ix_user_companies_company_id", "user_companies", ["company_id"])

    op.create_table(
        "company_settings",
        sa.Column("setting_id", sa.UUID(), nullable=False),
        sa.Column(
            "company_id", sa.UUID(),
            sa.ForeignKey("companies.company_id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("visa_expiration_days", sa.Integer(), nullable=False),
        sa.Column("visa_alerts_enabled", sa.Boolean(), nullable=False),
        sa.Column("deployment_alerts_enabled", sa.Boolean(), nullable=False),
        sa.Column("travel_alerts_enabled", sa.Boolean(), nullable=False),
        sa.Column("leave_alerts_enabled", sa.Boolean(), nullable=False),
        sa.Column("missed_schedule_alerts_enabled", sa.Boolean(), nullable=False),
        sa.Column("operational_remark_alerts_enabled", sa.Boolean(), nullable=False),
        sa.Column("performance_alerts_enabled", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("setting_id", name="pk_company_settings"),
        sa.UniqueConstraint("company_id", name="uq_company_settings_company_id"),
    )

    op.create_table(
        "company_theme_settings",
        sa.Column("company_theme_id", sa.UUID(), nullable=False),
        sa.Column(
            "company_id", sa.UUID(),
            sa.ForeignKey("companies.company_id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("theme_key", sa.String(length=50), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("company_theme_id", name="pk_company_theme_settings"),
        sa.UniqueConstraint("company_id", name="uq_company_theme_settings_company_id"),
    )


def downgrade() -> None:
    op.drop_table("company_theme_settings")
    op.drop_table("company_settings")
    op.drop_index("ix_user_companies_company_id", table_name="user_companies")
    op.drop_index("ix_user_companies_user_id", table_name="user_companies")
    op.drop_table("user_companies")
