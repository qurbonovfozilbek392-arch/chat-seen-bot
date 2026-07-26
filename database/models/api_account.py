from datetime import datetime

from sqlalchemy import (
    String,
    Boolean,
    Integer,
    DateTime,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from database.database import Base


class ApiAccount(Base):
    __tablename__ = "api_accounts"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(100),
    )

    api_url: Mapped[str] = mapped_column(
        String(500),
    )

    api_key: Mapped[str] = mapped_column(
        String(500),
    )

    currency: Mapped[str] = mapped_column(
        String(20),
        default="USD",
    )

    balance: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    services_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    panel_name: Mapped[str] = mapped_column(
        String(150),
        default="Unknown",
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    is_working: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    last_error: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    last_balance_check: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    last_sync: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )
