from datetime import datetime

from sqlalchemy import (
    String,
    Integer,
    Boolean,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from database.database import Base


class ServiceCategory(Base):
    __tablename__ = "service_categories"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    api_id: Mapped[int] = mapped_column(
        ForeignKey("api_accounts.id"),
        index=True,
    )

    name: Mapped[str] = mapped_column(
        String(255),
    )

    sort_order: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    services_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )
