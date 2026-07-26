from sqlalchemy import (
    select,
    update,
    delete,
)

from database.database import SessionLocal
from database.models.service import Service

from services.api_service import get_api
from services.api_client import ApiClient


async def clear_api_services(
    api_id: int,
):
    async with SessionLocal() as session:

        await session.execute(
            delete(Service).where(
                Service.api_id == api_id,
            )
        )

        await session.commit()


async def add_service(
    api_id: int,
    data: dict,
):
    async with SessionLocal() as session:

        service = Service(
            api_id=api_id,
            service_id=int(data.get("service", 0)),
            name=str(data.get("name", "")),
            display_name=str(data.get("name", "")),
            category=str(data.get("category", "")),
            type=str(data.get("type", "Default")),
            rate=float(data.get("rate", 0)),
            user_rate=float(data.get("rate", 0)),
            min_order=int(data.get("min", 0)),
            max_order=int(data.get("max", 0)),
            dripfeed=bool(data.get("dripfeed", False)),
            refill=bool(data.get("refill", False)),
            cancel=bool(data.get("cancel", False)),
            is_active=True,
            is_public=False,
            sort_order=0,
        )

        session.add(service)

        await session.commit()

        await session.refresh(service)

        return service

async def create_manual_service(
    api_id: int,
    data: dict,
):
    async with SessionLocal() as session:

        service = Service(
            api_id=api_id,
            service_id=int(data["service"]),
            name=data["name"],
            display_name=data["name"],
            category=data["category"],
            type=data.get("type", "Default"),
            rate=float(data["rate"]),
            user_rate=float(data["rate"]),
            min_order=int(data["min"]),
            max_order=int(data["max"]),
            dripfeed=bool(data.get("dripfeed", False)),
            refill=bool(data.get("refill", False)),
            cancel=bool(data.get("cancel", False)),
            is_active=False,
            is_public=False,
            sort_order=0,
        )

        session.add(service)

        await session.commit()

        await session.refresh(service)

        return service


async def get_service(
    service_id: int,
):
    async with SessionLocal() as session:

        return await session.get(
            Service,
            service_id,
        )


async def get_service_by_service_id(
    service_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service).where(
                Service.service_id == service_id,
            )
        )

        return result.scalar_one_or_none()


async def service_exists(
    api_id: int,
    service_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service).where(
                Service.api_id == api_id,
                Service.service_id == service_id,
            )
        )

        return result.scalar_one_or_none()

async def get_services(
    api_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service)
            .where(
                Service.api_id == api_id,
            )
            .order_by(
                Service.category,
                Service.service_id,
            )
        )

        return result.scalars().all()


async def get_inactive_services(
    api_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service)
            .where(
                Service.api_id == api_id,
                Service.is_public == False,
            )
            .order_by(
                Service.category,
                Service.service_id,
            )
        )

        return result.scalars().all()


async def get_categories(
    api_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service.category)
            .where(
                Service.api_id == api_id,
                Service.is_public == True,
            )
            .distinct()
            .order_by(
                Service.category,
            )
        )

        return result.scalars().all()


async def get_services_by_category(
    api_id: int,
    category: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service)
            .where(
                Service.api_id == api_id,
                Service.category == category,
                Service.is_public == True,
            )
            .order_by(
                Service.sort_order,
                Service.service_id,
            )
        )

        return result.scalars().all()


async def count_services(
    api_id: int,
):
    services = await get_services(api_id)

    return len(services)

from sqlalchemy import update


async def publish_service(
    service_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            update(Service)
            .where(Service.id == service_id)
            .values(
                is_public=True,
            )
        )

        await session.commit()

        return result.rowcount > 0


async def unpublish_service(
    service_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            update(Service)
            .where(Service.id == service_id)
            .values(
                is_public=False,
            )
        )

        await session.commit()

        return result.rowcount > 0


async def rename_service(
    service_id: int,
    display_name: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            update(Service)
            .where(Service.id == service_id)
            .values(
                display_name=display_name,
            )
        )

        await session.commit()

        return result.rowcount > 0


async def update_user_rate(
    service_id: int,
    price: float,
):
    async with SessionLocal() as session:

        result = await session.execute(
            update(Service)
            .where(Service.id == service_id)
            .values(
                user_rate=price,
            )
        )

        await session.commit()

        return result.rowcount > 0


async def update_sort_order(
    service_id: int,
    sort_order: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            update(Service)
            .where(Service.id == service_id)
            .values(
                sort_order=sort_order,
            )
        )

        await session.commit()

        return result.rowcount > 0

async def get_public_services(
    api_id: int,
    category: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service)
            .where(
                Service.api_id == api_id,
                Service.category == category,
                Service.is_public == True,
            )
            .order_by(
                Service.sort_order,
                Service.service_id,
            )
        )

        return result.scalars().all()


async def get_public_services_by_category(
    category: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service)
            .where(
                Service.category == category,
                Service.is_public == True,
            )
            .order_by(
                Service.sort_order,
                Service.service_id,
            )
        )

        return result.scalars().all()


async def get_api_service(
    api_id: int,
    service_id: int,
):
    api = await get_api(api_id)

    if not api:
        return None

    client = ApiClient(
        api.api_url,
        api.api_key,
    )

    return await client.get_service_by_id(
        service_id,
    )

async def get_services_by_category_name(
    category: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service)
            .where(
                Service.category == category,
                Service.is_public == True,
            )
            .order_by(
                Service.sort_order,
                Service.service_id,
            )
        )

        return result.scalars().all()

from sqlalchemy import update

async def update_service_description(
    service_id: int,
    description: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service).where(
                Service.id == service_id,
            )
        )

        service = result.scalar_one_or_none()

        if not service:
            return False

        await session.execute(
            update(Service)
            .where(Service.id == service_id)
            .values(
                description=description,
            )
        )

        await session.commit()

        return True

from sqlalchemy import update


async def update_service_description(
    service_id: int,
    description: str,
):
    async with SessionLocal() as session:
        result = await session.execute(
            update(Service)
            .where(
                Service.id == service_id
            )
            .values(
                description=description,
            )
        )

        await session.commit()

        return result.rowcount > 0
