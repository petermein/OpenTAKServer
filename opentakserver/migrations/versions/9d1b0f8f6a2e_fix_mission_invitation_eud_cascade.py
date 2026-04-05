"""Fix mission invitation EUD foreign key cascade

Revision ID: 9d1b0f8f6a2e
Revises: 6a7929c07690
Create Date: 2026-04-05 09:20:00.000000

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "9d1b0f8f6a2e"
down_revision = "6a7929c07690"
branch_labels = None
depends_on = None


def _drop_client_uid_foreign_keys(batch_op):
    inspector = sa.inspect(op.get_bind())
    for fk in inspector.get_foreign_keys("mission_invitations"):
        if fk.get("referred_table") != "euds":
            continue
        if fk.get("constrained_columns") != ["client_uid"]:
            continue
        if fk.get("name"):
            batch_op.drop_constraint(fk["name"], type_="foreignkey")


def upgrade():
    with op.batch_alter_table("mission_invitations", schema=None) as batch_op:
        _drop_client_uid_foreign_keys(batch_op)
        batch_op.create_foreign_key(
            "mission_invitation_eud", "euds", ["client_uid"], ["uid"], ondelete="CASCADE"
        )


def downgrade():
    with op.batch_alter_table("mission_invitations", schema=None) as batch_op:
        _drop_client_uid_foreign_keys(batch_op)
        batch_op.create_foreign_key(
            "mission_invitation_eud", "euds", ["client_uid"], ["uid"]
        )
