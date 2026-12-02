"""Create fresh-RDS audit, request, diary and review tables."""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "f3_audit_requests"
down_revision: Union[str, Sequence[str], None] = "f2_operational"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "audit_logs",
        sa.Column("audit_id", sa.UUID(), nullable=False),
        sa.Column("user_id", sa.UUID(), nullable=False),
        sa.Column("company_id", sa.UUID(), nullable=True),
        sa.Column("action", sa.String(length=50), nullable=False),
        sa.Column("entity_type", sa.String(length=50), nullable=False),
        sa.Column("entity_id", sa.UUID(), nullable=True),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("old_values", sa.JSON(), nullable=True),
        sa.Column("new_values", sa.JSON(), nullable=True),
        sa.Column("ip_address", sa.String(length=45), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("audit_id", name="pk_audit_logs"),
    )

    op.create_table(
        "delete_requests",
        sa.Column("request_id", sa.UUID(), nullable=False),
        sa.Column("requested_by", sa.UUID(), nullable=False),
        sa.Column(
            "company_id", sa.UUID(),
            sa.ForeignKey("companies.company_id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column("entity_type", sa.String(length=50), nullable=False),
        sa.Column("entity_id", sa.UUID(), nullable=False),
        sa.Column("reason", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("reviewed_by", sa.UUID(), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(), nullable=True),
        sa.Column("review_comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("request_id", name="pk_delete_requests"),
    )

    op.create_table(
        "engineer_deletion_requests",
        sa.Column("request_id", sa.UUID(), nullable=False),
        sa.Column(
            "engineer_id", sa.UUID(),
            sa.ForeignKey("engineers.engineer_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column(
            "requested_by", sa.UUID(),
            sa.ForeignKey("users.user_id", ondelete="RESTRICT"),
            nullable=False,
        ),
        sa.Column(
            "company_id", sa.UUID(),
            sa.ForeignKey("companies.company_id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("reviewed_by", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(), nullable=True),
        sa.Column("review_comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("request_id", name="pk_engineer_deletion_requests"),
    )

    op.create_table(
        "engineer_status_change_requests",
        sa.Column("request_id", sa.UUID(), nullable=False),
        sa.Column("engineer_id", sa.UUID(), sa.ForeignKey("engineers.engineer_id", ondelete="SET NULL"), nullable=True),
        sa.Column("requested_by", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("current_status", sa.String(length=30), nullable=False),
        sa.Column("requested_status", sa.String(length=30), nullable=False),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("reviewed_by", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(), nullable=True),
        sa.Column("review_comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("request_id", name="pk_engineer_status_change_requests"),
    )

    op.create_table(
        "deployment_diary",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("engineer_id", sa.UUID(), sa.ForeignKey("engineers.engineer_id"), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id"), nullable=False),
        sa.Column("schedule_id", sa.UUID(), sa.ForeignKey("schedules.schedule_id", ondelete="SET NULL"), nullable=True),
        sa.Column("entry_date", sa.Date(), nullable=False),
        sa.Column("entry", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("id", name="pk_deployment_diary"),
    )

    op.create_table(
        "review_tasks",
        sa.Column("task_id", sa.UUID(), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("engineer_id", sa.UUID(), sa.ForeignKey("engineers.engineer_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("task_type", sa.String(length=50), nullable=False),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("current_tier", sa.String(length=50), nullable=True),
        sa.Column("proposed_tier", sa.String(length=50), nullable=True),
        sa.Column("eligibility_details", sa.Text(), nullable=True),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("reviewed_by", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("review_notes", sa.Text(), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("task_id", name="pk_review_tasks"),
    )


def downgrade() -> None:
    op.drop_table("review_tasks")
    op.drop_table("deployment_diary")
    op.drop_table("engineer_status_change_requests")
    op.drop_table("engineer_deletion_requests")
    op.drop_table("delete_requests")
    op.drop_table("audit_logs")
