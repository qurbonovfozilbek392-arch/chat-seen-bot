from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Integer,
    String,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from database.database import Base


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    telegram_id: Mapped[int] = mapped_column(
        BigInteger,
        index=True,
    )

    api_id: Mapped[int] = mapped_column(
        ForeignKey("api_accounts.id"),
        index=True,
    )

    service_id: Mapped[int] = mapped_column(
        Integer,
        index=True,
    )

    api_order_id: Mapped[str] = mapped_column(
        String(100),
        default="",
    )

    service_name: Mapped[str] = mapped_column(
        String(500),
    )

    link: Mapped[str] = mapped_column(
        String(1000),
    )

    quantity: Mapped[int] = mapped_column(
        Integer,
    )

    price: Mapped[float] = mapped_column(
        Integer,
    )

    start_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    remains: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="Pending",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )
