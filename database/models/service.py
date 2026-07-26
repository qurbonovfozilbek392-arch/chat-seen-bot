from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    Boolean,
    Float,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from database.database import Base


class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    api_id: Mapped[int] = mapped_column(
        ForeignKey("api_accounts.id"),
        index=True,
    )

    service_id: Mapped[int] = mapped_column(
        Integer,
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(500),
    )

    category: Mapped[str] = mapped_column(
        String(255),
    )

    type: Mapped[str] = mapped_column(
        String(100),
        default="Default",
    )

    rate: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    user_rate: Mapped[float] = mapped_column(
        Float,
        default=0,
    )

    min_order: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    max_order: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    dripfeed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    refill: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    cancel: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    display_name: Mapped[str] = mapped_column(
        String(500),
        default="",
    )

    description: Mapped[str] = mapped_column(
        String(3000),
        default="",
    )

    is_public: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    sort_order: Mapped[int] = mapped_column(
        Integer,
        default=0,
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
