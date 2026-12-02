"""Create fresh-RDS ION skill and bulk-upload tables."""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "f4_ion_upload"
down_revision: Union[str, Sequence[str], None] = "f3_audit_requests"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "ion_skill_tools",
        sa.Column("tool_id", sa.UUID(), nullable=False),
        sa.Column("tool_name", sa.String(length=150), nullable=False),
        sa.Column("display_order", sa.Integer(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("tool_id", name="pk_ion_skill_tools"),
        sa.UniqueConstraint("tool_name", name="uq_ion_skill_tools_tool_name"),
    )

    op.create_table(
        "ion_skill_experiences",
        sa.Column("experience_id", sa.UUID(), nullable=False),
        sa.Column("engineer_id", sa.UUID(), sa.ForeignKey("engineers.engineer_id", ondelete="CASCADE"), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("where_location", sa.Text(), nullable=False),
        sa.Column("start_date", sa.Date(), nullable=True),
        sa.Column("end_date", sa.Date(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("experience_id", name="pk_ion_skill_experiences"),
    )

    op.create_table(
        "ion_skill_assessments",
        sa.Column("assessment_id", sa.UUID(), nullable=False),
        sa.Column("experience_id", sa.UUID(), sa.ForeignKey("ion_skill_experiences.experience_id", ondelete="CASCADE"), nullable=False),
        sa.Column("engineer_id", sa.UUID(), sa.ForeignKey("engineers.engineer_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("tool_id", sa.UUID(), sa.ForeignKey("ion_skill_tools.tool_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("skill_level", sa.Integer(), nullable=False),
        sa.Column("assessment_comment", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("assessment_id", name="pk_ion_skill_assessments"),
        sa.UniqueConstraint("experience_id", "tool_id", name="ion_skill_assessments_unique_tool_per_experience"),
        sa.CheckConstraint("skill_level >= 1 AND skill_level <= 4", name="ion_skill_assessments_level_check"),
    )

    op.create_table(
        "bulk_uploads",
        sa.Column("upload_id", sa.UUID(), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("uploaded_by", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("file_name", sa.String(), nullable=False),
        sa.Column("upload_type", sa.String(), nullable=False),
        sa.Column("total_rows", sa.Integer(), nullable=False),
        sa.Column("valid_rows", sa.Integer(), nullable=False),
        sa.Column("error_rows", sa.Integer(), nullable=False),
        sa.Column("duplicate_rows", sa.Integer(), nullable=False),
        sa.Column("existing_rows", sa.Integer(), nullable=False),
        sa.Column("warning_rows", sa.Integer(), nullable=False),
        sa.Column("imported_rows", sa.Integer(), nullable=False),
        sa.Column("failed_rows", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(), nullable=False),
        sa.Column("report_file", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=True),
        sa.Column("completed_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("upload_id", name="pk_bulk_uploads"),
    )


def downgrade() -> None:
    op.drop_table("bulk_uploads")
    op.drop_table("ion_skill_assessments")
    op.drop_table("ion_skill_experiences")
    op.drop_table("ion_skill_tools")
