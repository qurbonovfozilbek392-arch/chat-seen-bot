from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database.database import SessionLocal
from database.models.user import User


async def get_user(telegram_id: int):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == telegram_id)
        )
        return result.scalar_one_or_none()


async def create_user(
    telegram_id: int,
    full_name: str,
    username: str | None,
    is_admin: bool = False,
):
    async with SessionLocal() as session:
        user = User(
            telegram_id=telegram_id,
            full_name=full_name,
            username=username,
            wallet_id=f"CS{telegram_id}",
            pin_code=None,
            is_admin=is_admin,
        )

        session.add(user)

        try:
            await session.commit()
            await session.refresh(user)
            return user

        except IntegrityError:
            await session.rollback()

            result = await session.execute(
                select(User).where(User.telegram_id == telegram_id)
            )
            return result.scalar_one()


async def get_or_create_user(
    telegram_id: int,
    full_name: str,
    username: str | None,
    is_admin: bool = False,
):
    user = await get_user(telegram_id)

    if user:
        return user

    return await create_user(
        telegram_id=telegram_id,
        full_name=full_name,
        username=username,
        is_admin=is_admin,
    )
