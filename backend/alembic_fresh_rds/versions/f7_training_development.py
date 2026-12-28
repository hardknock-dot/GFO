"""Add Training & Development (Shift Training Assessment) tables.

Revision ID: f7_training_development
Revises: f6_engineer_site_transfer
Create Date: 2026-12-28
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op


revision: str = "f7_training_development"
down_revision: Union[str, Sequence[str], None] = "f6_engineer_site_transfer"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "training_programs",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=True),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("TRUE")),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_training_programs_company_id", "training_programs", ["company_id"])

    op.create_table(
        "engineer_training_records",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("engineer_id", sa.UUID(), sa.ForeignKey("engineers.engineer_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("training_program_id", sa.UUID(), sa.ForeignKey("training_programs.id", ondelete="SET NULL"), nullable=True),
        sa.Column("trainer_user_id", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("training_status", sa.String(length=30), nullable=False, server_default="NOT_STARTED"),
        sa.Column("start_date", sa.Date(), nullable=True),
        sa.Column("completion_date", sa.Date(), nullable=True),
        sa.Column("laptop_issue_date", sa.Date(), nullable=True),
        sa.Column("remarks", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.CheckConstraint(
            "training_status IN ('NOT_STARTED', 'SCHEDULED', 'IN_PROGRESS', 'COMPLETED', 'ON_HOLD')",
            name="ck_etr_training_status",
        ),
    )
    op.create_index("ix_etr_company_id", "engineer_training_records", ["company_id"])
    op.create_index("ix_etr_engineer_id", "engineer_training_records", ["engineer_id"])
    op.create_index("ix_etr_trainer_user_id", "engineer_training_records", ["trainer_user_id"])
    op.create_index("ix_etr_company_status", "engineer_training_records", ["company_id", "training_status"])

    op.create_table(
        "training_sessions",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("training_record_id", sa.UUID(), sa.ForeignKey("engineer_training_records.id", ondelete="CASCADE"), nullable=False),
        sa.Column("session_date", sa.Date(), nullable=False),
        sa.Column("training_stage", sa.String(length=20), nullable=False),
        sa.Column("topic", sa.String(length=255), nullable=False),
        sa.Column("trainer_user_id", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("duration", sa.String(length=50), nullable=True),
        sa.Column("remarks", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.CheckConstraint(
            "training_stage IN ('PRE_LAPTOP', 'POST_LAPTOP')",
            name="ck_training_sessions_stage",
        ),
    )
    op.create_index("ix_training_sessions_training_record_id", "training_sessions", ["training_record_id"])

    op.create_table(
        "training_assessments",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("training_record_id", sa.UUID(), sa.ForeignKey("engineer_training_records.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("engineer_id", sa.UUID(), sa.ForeignKey("engineers.engineer_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("company_id", sa.UUID(), sa.ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False),
        sa.Column("assessor_user_id", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("assessment_date", sa.Date(), nullable=False),
        sa.Column("total_score", sa.Numeric(5, 2), nullable=True),
        sa.Column("rag_classification", sa.String(length=10), nullable=True),
        sa.Column("analysis_by_engineer", sa.Text(), nullable=True),
        sa.Column("strengths", sa.Text(), nullable=True),
        sa.Column("improvement_areas", sa.Text(), nullable=True),
        sa.Column("recommended_actions", sa.Text(), nullable=True),
        sa.Column("additional_remarks", sa.Text(), nullable=True),
        sa.Column("assessment_status", sa.String(length=20), nullable=False, server_default="DRAFT"),
        sa.Column("return_reason", sa.Text(), nullable=True),
        sa.Column("revision_number", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("submitted_at", sa.DateTime(), nullable=True),
        sa.Column("approved_by", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("approved_at", sa.DateTime(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("updated_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.CheckConstraint(
            "assessment_status IN ('DRAFT', 'SUBMITTED', 'RETURNED', 'APPROVED')",
            name="ck_ta_assessment_status",
        ),
        sa.CheckConstraint(
            "rag_classification IS NULL OR rag_classification IN ('GREEN', 'AMBER', 'RED')",
            name="ck_ta_rag_classification",
        ),
        sa.CheckConstraint(
            "total_score IS NULL OR (total_score >= 0 AND total_score <= 70)",
            name="ck_ta_total_score_range",
        ),
    )
    op.create_index("ix_ta_training_record_id", "training_assessments", ["training_record_id"])
    op.create_index("ix_ta_engineer_id", "training_assessments", ["engineer_id"])
    op.create_index("ix_ta_company_id", "training_assessments", ["company_id"])
    op.create_index("ix_ta_assessor_user_id", "training_assessments", ["assessor_user_id"])
    op.create_index("ix_ta_company_status", "training_assessments", ["company_id", "assessment_status"])
    op.create_index("ix_ta_company_rag", "training_assessments", ["company_id", "rag_classification"])

    op.create_table(
        "training_assessment_scores",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("assessment_id", sa.UUID(), sa.ForeignKey("training_assessments.id", ondelete="CASCADE"), nullable=False),
        sa.Column("criterion_key", sa.String(length=40), nullable=False),
        sa.Column("score", sa.Numeric(4, 2), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("assessment_id", "criterion_key", name="uq_tas_assessment_criterion"),
        sa.CheckConstraint(
            "criterion_key IN ('SAFETY', 'LEARNING_ATTITUDE', 'OWNERSHIP', 'BEHAVIOUR', 'CONFIDENCE', 'MINDSET', 'COMMUNICATION')",
            name="ck_tas_criterion_key",
        ),
        sa.CheckConstraint("score >= 0 AND score <= 10", name="ck_tas_score_range"),
    )
    op.create_index("ix_tas_assessment_id", "training_assessment_scores", ["assessment_id"])

    op.create_table(
        "training_assessment_history",
        sa.Column("id", sa.UUID(), nullable=False),
        sa.Column("assessment_id", sa.UUID(), sa.ForeignKey("training_assessments.id", ondelete="CASCADE"), nullable=False),
        sa.Column("action", sa.String(length=50), nullable=False),
        sa.Column("previous_values", sa.JSON(), nullable=True),
        sa.Column("new_values", sa.JSON(), nullable=True),
        sa.Column("performed_by", sa.UUID(), sa.ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_tah_assessment_id", "training_assessment_history", ["assessment_id"])


def downgrade() -> None:
    op.drop_table("training_assessment_history")
    op.drop_table("training_assessment_scores")
    op.drop_table("training_assessments")
    op.drop_table("training_sessions")
    op.drop_table("engineer_training_records")
    op.drop_table("training_programs")

