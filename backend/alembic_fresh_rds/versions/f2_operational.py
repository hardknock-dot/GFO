"""Create fresh-RDS engineer and operational tables."""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "f2_operational"
down_revision: Union[str, Sequence[str], None] = "f1_tenant_settings"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "engineers",
        sa.Column("engineer_id", sa.UUID(), nullable=False),
        sa.Column("company_id", sa.UUID(), nullable=False),
        sa.Column("engineer_name", sa.String(length=150), nullable=False),
        sa.Column("goes_by", sa.String(length=100), nullable=True),
        sa.Column("employee_id", sa.String(length=50), nullable=True),
        sa.Column("orbit_id", sa.String(length=50), nullable=False),
        sa.Column("level", sa.String(length=100), nullable=True),
        sa.Column("date_of_joining", sa.Date(), nullable=True),
        sa.Column("primary_tool", sa.String(length=100), nullable=True),
        sa.Column("customer_experience", sa.String(length=100), nullable=True),
        sa.Column("industry_experience", sa.String(length=100), nullable=True),
        sa.Column("status", sa.String(length=30), nullable=True),
        sa.Column("email", sa.String(length=255), nullable=True),
        sa.Column("phone_number", sa.String(length=30), nullable=True),
        sa.Column("avatar_url", sa.String(length=1000), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("engineer_id", name="pk_engineers"),
    )

    op.create_table(
        "schedules",
        sa.Column("schedule_id", sa.UUID(), nullable=False),
        sa.Column(
            "engineer_id", sa.UUID(),
            sa.ForeignKey("engineers.engineer_id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column(
            "senior_engineer_id", sa.UUID(),
            sa.ForeignKey("engineers.engineer_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column(
            "owner_id", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("support_type", sa.String(length=50), nullable=False),
        sa.Column("country", sa.String(length=100), nullable=False),
        sa.Column("fab_city", sa.String(length=100), nullable=True),
        sa.Column("fab_site", sa.String(length=150), nullable=True),
        sa.Column("start_date", sa.Date(), nullable=False),
        sa.Column("end_date", sa.Date(), nullable=True),
        sa.Column("schedule_status", sa.String(length=20), nullable=True),
        sa.Column("remarks", sa.Text(), nullable=True),
        sa.Column("comment_status", sa.String(length=30), nullable=True),
        sa.Column("comment_adressal", sa.Boolean(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("schedule_id", name="pk_schedules"),
    )

    op.create_table(
        "skills",
        sa.Column("skill_id", sa.UUID(), nullable=False),
        sa.Column("engineer_id", sa.UUID(), nullable=False),
        sa.Column("country", sa.String(length=100), nullable=True),
        sa.Column("fab", sa.String(length=150), nullable=True),
        sa.Column("wafer_size", sa.String(length=50), nullable=True),
        sa.Column("tool_type", sa.String(length=100), nullable=True),
        sa.Column("start_date", sa.Date(), nullable=True),
        sa.Column("end_date", sa.Date(), nullable=True),
        sa.Column("number_of_tools", sa.Integer(), nullable=True),
        sa.Column("role", sa.String(length=100), nullable=True),
        sa.Column("previous_process_startup", sa.Boolean(), nullable=True),
        sa.Column("previous_cm_pm", sa.Boolean(), nullable=True),
        sa.Column("ready_for_primary_role", sa.Boolean(), nullable=True),
        sa.Column("comments", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("skill_id", name="pk_skills"),
    )

    op.create_table(
        "visa_details",
        sa.Column("visa_id", sa.UUID(), nullable=False),
        sa.Column(
            "engineer_id", sa.UUID(),
            sa.ForeignKey("engineers.engineer_id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column(
            "owner_id", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("country", sa.String(length=100), nullable=False),
        sa.Column("visa_type", sa.String(length=100), nullable=True),
        sa.Column("applied_on", sa.Date(), nullable=True),
        sa.Column("visa_start_date", sa.Date(), nullable=True),
        sa.Column("visa_end_date", sa.Date(), nullable=True),
        sa.Column("comments", sa.Text(), nullable=True),
        sa.Column("comment_status", sa.String(length=30), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("visa_id", name="pk_visa_details"),
    )

    op.create_table(
        "leaves",
        sa.Column("leave_id", sa.UUID(), nullable=False),
        sa.Column("engineer_id", sa.UUID(), nullable=False),
        sa.Column(
            "owner_id", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("leave_type", sa.String(length=50), nullable=True),
        sa.Column("requested_date", sa.Date(), nullable=True),
        sa.Column("requested_on", sa.Date(), nullable=True),
        sa.Column("approval_status", sa.String(length=30), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("leave_id", name="pk_leaves"),
    )

    op.create_table(
        "travel_arrangements",
        sa.Column("travel_id", sa.UUID(), nullable=False),
        sa.Column(
            "schedule_id", sa.UUID(),
            sa.ForeignKey("schedules.schedule_id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column(
            "owner_id", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("booking_date", sa.Date(), nullable=True),
        sa.Column("travel_date", sa.Date(), nullable=True),
        sa.Column("purpose", sa.String(length=100), nullable=True),
        sa.Column("comments", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("travel_id", name="pk_travel_arrangements"),
    )

    op.create_table(
        "performances",
        sa.Column("performance_id", sa.UUID(), nullable=False),
        sa.Column("schedule_id", sa.UUID(), nullable=False),
        sa.Column(
            "owner_id", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("actual_start_date", sa.Date(), nullable=True),
        sa.Column("actual_end_date", sa.Date(), nullable=True),
        sa.Column("escalation", sa.Boolean(), nullable=True),
        sa.Column("escalation_reason", sa.Text(), nullable=True),
        sa.Column("feedback", sa.Text(), nullable=True),
        sa.Column("score", sa.Numeric(precision=3, scale=1), nullable=True),
        sa.Column("attachment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("performance_id", name="pk_performances"),
    )

    op.create_table(
        "missed_schedules",
        sa.Column("missed_schedule_id", sa.UUID(), nullable=False),
        sa.Column(
            "schedule_id", sa.UUID(),
            sa.ForeignKey("schedules.schedule_id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column(
            "owner_id", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("requested_start_date", sa.Date(), nullable=True),
        sa.Column("requested_end_date", sa.Date(), nullable=True),
        sa.Column("actual_start_date", sa.Date(), nullable=True),
        sa.Column("actual_end_date", sa.Date(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("evidence", sa.Text(), nullable=True),
        sa.Column("delay_reason", sa.Text(), nullable=True),
        sa.Column("delay_responsible", sa.Text(), nullable=True),
        sa.Column("delay_comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("missed_schedule_id", name="pk_missed_schedules"),
    )


def downgrade() -> None:
    op.drop_table("missed_schedules")
    op.drop_table("performances")
    op.drop_table("travel_arrangements")
    op.drop_table("leaves")
    op.drop_table("visa_details")
    op.drop_table("skills")
    op.drop_table("schedules")
    op.drop_table("engineers")
