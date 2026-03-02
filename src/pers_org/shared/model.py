from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Table
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class SystemFieldsMixin:
    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    updated_by_uri: Mapped[str | None] = mapped_column(String, nullable=True)
    updated_by_description: Mapped[str | None] = mapped_column(String, nullable=True)


persoon_organisatie = Table(
    "persoon_organisatie",
    Base.metadata,
    Column("persoon_id", Integer, ForeignKey("persoon.id"), primary_key=True),
    Column("organisatie_id", Integer, ForeignKey("organisatie.id"), primary_key=True),
)
