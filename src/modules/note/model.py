import uuid
from datetime import UTC, datetime

from sqlalchemy.orm import Mapped, mapped_column

from sqlalchemy import DateTime, String, UniqueConstraint, Uuid
from src.sqlalchemy.base_model import SqlAlchemyBaseModel


class NoteModel(SqlAlchemyBaseModel):
    __tablename__ = "note"
    __table_args__ = (UniqueConstraint("note_title", name="note_unique"),)

    note_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        unique=True,
        default=uuid.uuid4,
        nullable=False,
    )
    note_title: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    note_content: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(UTC),
    )
