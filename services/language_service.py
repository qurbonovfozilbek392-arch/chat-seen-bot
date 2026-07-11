from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User


async def get_language(telegram_id: int) -> str:
    async with SessionLocal() as session:
        result = await session.execute(
            select(User.language).where(
                User.telegram_id == telegram_id
            )
        )

        language = result.scalar_one_or_none()

        return language or "uz"


async def set_language(
    telegram_id: int,
    language: str,
) -> bool:
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        user = result.scalar_one_or_none()

        if not user:
            return False

        user.language = language

        first_registration = False

        if not user.registration_completed:
            user.registration_completed = True
            first_registration = True

        await session.commit()

        return first_registration
