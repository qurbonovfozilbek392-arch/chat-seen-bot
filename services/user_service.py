from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database.database import SessionLocal
from database.models.user import User
from utils.wallet import generate_wallet_id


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
    invited_by: int | None = None,
):
    async with SessionLocal() as session:
        wallet_id = await generate_wallet_id()

        user = User(
            telegram_id=telegram_id,
            full_name=full_name,
            username=username,
            wallet_id=wallet_id,
            is_admin=is_admin,
            invited_by=invited_by,
        )

        session.add(user)

        try:
            await session.commit()
            await session.refresh(user)
            return user

        except IntegrityError:
            await session.rollback()

            result = await session.execute(
                select(User).where(
                    User.telegram_id == telegram_id
                )
            )

            return result.scalar_one()


async def get_or_create_user(
    telegram_id: int,
    full_name: str,
    username: str | None,
    is_admin: bool = False,
    invited_by: int | None = None,
):
    user = await get_user(telegram_id)

    if user:
        if not user.wallet_id:
            async with SessionLocal() as session:
                db_user = await session.scalar(
                    select(User).where(
                        User.telegram_id == telegram_id
                    )
                )

                db_user.wallet_id = await generate_wallet_id()

                await session.commit()
                await session.refresh(db_user)

                return db_user

        return user

    return await create_user(
        telegram_id=telegram_id,
        full_name=full_name,
        username=username,
        is_admin=is_admin,
        invited_by=invited_by,
    )

async def get_user_by_telegram_id(telegram_id: int):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        return result.scalar_one_or_none()

async def update_invited_by(
    telegram_id: int,
    invited_by: int,
):
    async with SessionLocal() as session:
        user = await session.scalar(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        if user is None:
            return False

        if user.invited_by is not None:
            return True

        user.invited_by = invited_by

        await session.commit()

        return True
