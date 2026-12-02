"""Add the deferred approved user-to-engineer integrity constraint."""

from typing import Sequence, Union

from alembic import op


revision: str = "f5_integrity"
down_revision: Union[str, Sequence[str], None] = "f4_ion_upload"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_foreign_key(
        "fk_users_engineer_id_engineers",
        "users",
        "engineers",
        ["engineer_id"],
        ["engineer_id"],
        ondelete="SET NULL",
    )


def downgrade() -> None:
    op.drop_constraint("fk_users_engineer_id_engineers", "users", type_="foreignkey")
