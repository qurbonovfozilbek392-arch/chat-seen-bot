from sqlalchemy import select, delete

from database.database import SessionLocal
from database.models.platform import Platform


async def create_platform(
    name: str,
    icon: str,
):
    async with SessionLocal() as session:
        platform = Platform(
            name=name,
            icon=icon,
        )

        session.add(platform)
        await session.commit()

        return platform


async def get_platforms():
    async with SessionLocal() as session:
        result = await session.execute(
            select(Platform)
            .order_by(
                Platform.sort_order,
                Platform.id,
            )
        )

        return result.scalars().all()


async def get_platform(
    platform_id: int,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Platform).where(
                Platform.id == platform_id,
            )
        )

        return result.scalar_one_or_none()


async def get_platform_by_name(
    name: str,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Platform).where(
                Platform.name == name,
            )
        )

        return result.scalar_one_or_none()


async def delete_platform(
    platform_id: int,
):
    async with SessionLocal() as session:
        platform = await get_platform(
            platform_id,
        )

        if not platform:
            return False

        await session.execute(
            delete(Platform).where(
                Platform.id == platform_id,
            )
        )

        await session.commit()

        return True

from sqlalchemy import update


async def update_platform_status(
    platform_id: int,
    status: bool,
):
    async with SessionLocal() as session:
        await session.execute(
            update(Platform)
            .where(
                Platform.id == platform_id,
            )
            .values(
                is_active=status,
            )
        )

        await session.commit()
