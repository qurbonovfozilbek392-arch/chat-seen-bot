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

from sqlalchemy import func, or_


async def get_users_statistics():
    async with SessionLocal() as session:
        total = await session.scalar(
            select(func.count()).select_from(User)
        )

        premium = await session.scalar(
            select(func.count()).select_from(User).where(
                User.is_premium.is_(True)
            )
        )

        admins = await session.scalar(
            select(func.count()).select_from(User).where(
                User.is_admin.is_(True)
            )
        )

        banned = await session.scalar(
            select(func.count()).select_from(User).where(
                User.is_banned.is_(True)
            )
        )

        return {
            "total": total or 0,
            "premium": premium or 0,
            "admins": admins or 0,
            "banned": banned or 0,
        }


async def search_user(query: str):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                or_(
                    User.telegram_id == int(query)
                    if query.isdigit() else False,
                    User.username.ilike(f"%{query}%"),
                    User.wallet_id.ilike(f"%{query}%"),
                )
            )
        )

        return result.scalar_one_or_none()

async def get_user_by_id(user_id: int):
    async with SessionLocal() as session:
        return await session.get(User, user_id)

async def get_last_20_users():
    async with SessionLocal() as session:
        result = await session.execute(
            select(User)
            .order_by(
                User.id.desc()
            )
            .limit(20)
        )

        return result.scalars().all()
