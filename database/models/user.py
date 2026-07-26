from datetime import datetime

from sqlalchemy import BigInteger, String, Boolean, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from database.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    invited_by: Mapped[int | None] = mapped_column(
        nullable=True,
    )

    telegram_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True,
        index=True,
    )

    full_name: Mapped[str] = mapped_column(String(255))

    username: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    wallet_id: Mapped[str | None] = mapped_column(
        String(20),
        unique=True,
        nullable=True,
    )

    pin_hash: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
   )

    wallet_status: Mapped[str] = mapped_column(
        String(20),
        default="active",
    )

    is_banned: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    ban_reason: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    banned_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    pin_attempts: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )
 
    blocked_until: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    language: Mapped[str] = mapped_column(
        String(5),
        default="uz",
    )

    balance: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    is_admin: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    is_premium: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    registration_completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )

    premium_until: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    last_birthday_reward_year: Mapped[int | None] = mapped_column(
        nullable=True,
    )

    birth_date: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )
