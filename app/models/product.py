"""Product ORM model."""
from __future__ import annotations

from decimal import Decimal

from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class Product(Base):
    """Represents a sellable product and its base pricing info."""

    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    base_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2, asdecimal=True), nullable=False
    )
    category: Mapped[str | None] = mapped_column(String(120), nullable=True)
    stock: Mapped[int] = mapped_column(default=0)

    def __repr__(self) -> str:  # pragma: no cover - debug helper
        return f"Product(id={self.id!r}, name={self.name!r})"
