from datetime import datetime
from enum import StrEnum
from uuid import UUID

from sqlalchemy import String, DateTime, ForeignKey, ARRAY
from sqlalchemy.orm import mapped_column, Mapped

from app.core.database import Base

class Scope(StrEnum):
    READ = 'read'
    WRITE =  'write'
    ADMIN = 'admin'

class ApiKey(Base):
    __tablename__ = 'api_keys'

    user_id: Mapped[UUID] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), index=True)

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    prefix: Mapped[str] = mapped_column(String(16), unique=True, index=True)
    key_hash : Mapped[str] = mapped_column(String(64), unique=True)

    scopes: Mapped[list[str]] = mapped_column(ARRAY(String(50)))

    expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )

    revoked_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )
    last_used_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True)
    )