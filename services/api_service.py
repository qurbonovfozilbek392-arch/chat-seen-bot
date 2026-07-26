from sqlalchemy import select

from database.database import SessionLocal
from database.models.api_account import ApiAccount


async def create_api(
    name: str,
    api_url: str,
    api_key: str,
    currency: str = "USD",
):
    async with SessionLocal() as session:

        api = ApiAccount(
            name=name,
            api_url=api_url,
            api_key=api_key,
            currency=currency,
        )

        session.add(api)

        await session.commit()
        await session.refresh(api)

        return api


async def get_apis():
    async with SessionLocal() as session:

        result = await session.execute(
            select(ApiAccount)
            .order_by(ApiAccount.id)
        )

        return result.scalars().all()

async def get_api_by_name(
    name: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(ApiAccount).where(
                ApiAccount.name == name,
            )
        )

        return result.scalar_one_or_none()

async def get_api(
    api_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(ApiAccount).where(
                ApiAccount.id == api_id,
            )
        )

        return result.scalar_one_or_none()


async def delete_api(
    api_id: int,
):
    async with SessionLocal() as session:

        api = await session.get(
            ApiAccount,
            api_id,
        )

        if not api:
            return False

        await session.delete(api)
        await session.commit()

        return True

async def update_api(
    api_id: int,
    name: str,
    api_url: str,
    api_key: str,
    currency: str,
):
    async with SessionLocal() as session:

        api = await session.get(
            ApiAccount,
            api_id,
        )

        if not api:
            return False

        api.name = name
        api.api_url = api_url
        api.api_key = api_key
        api.currency = currency

        await session.commit()

        return True


async def update_api_status(
    api_id: int,
    status: bool,
):
    async with SessionLocal() as session:

        api = await session.get(
            ApiAccount,
            api_id,
        )

        if not api:
            return False

        api.is_active = status

        await session.commit()

        return True


async def update_api_balance(
    api_id: int,
    balance: int,
):
    async with SessionLocal() as session:

        api = await session.get(
            ApiAccount,
            api_id,
        )

        if not api:
            return False

        api.balance = balance

        await session.commit()

        return True

async def update_api_status_info(
    api_id: int,
    is_working: bool,
    last_error: str | None = None,
):
    async with SessionLocal() as session:

        api = await session.get(
            ApiAccount,
            api_id,
        )

        if not api:
            return False

        api.is_working = is_working
        api.last_error = last_error

        await session.commit()

        return True
