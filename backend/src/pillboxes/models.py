from datetime import datetime

from sqlalchemy import String, Enum, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from backend.src.database import Base


class Pillbox(Base):
    __tablename__ = 'pillboxes'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    serial_number: Mapped[str] = mapped_column(String(50), unique=True)
    device_token_hash: Mapped[str] = mapped_column(String(255))
    model: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(Enum('available', 'avalible', 'offline', 'assigned', 'maintenance', 'active', 'error'))
    last_seen_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime)
    updated_at: Mapped[datetime] = mapped_column(DateTime)