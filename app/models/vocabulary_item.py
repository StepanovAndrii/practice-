from sqlalchemy import UUID as SQLALCHEMY_UUID, String, DateTime, ForeignKey, UniqueConstraint, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from uuid import UUID
from datetime import datetime, UTC

from app.models.item_metadata import ItemMetadata

class VocabularyItem(Base):
    __tablename__ = 'vocabulary_items'

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )
    term: Mapped[str] = mapped_column(
        String,
        nullable=False
    )
    translation: Mapped[str | None] = mapped_column(
        String,
        nullable=True,
        default=None
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC)
    )
    vocabulary_id: Mapped[UUID] = mapped_column(
        SQLALCHEMY_UUID,
        ForeignKey('vocabularies.id', ondelete='CASCADE'),
        nullable=False,
        index=True
    )
    item_metadata: Mapped[ItemMetadata] = relationship(
        uselist=False,
        cascade='all, delete-orphan',
        passive_deletes=True
    )

    __table_args__ = (
        UniqueConstraint(term, vocabulary_id, name='uq_vocabulary_item_term_vocabulary_id'),
    )