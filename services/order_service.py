from sqlalchemy import (
    select,
    update,
    delete,
)

from database.database import SessionLocal

from database.models.order import Order


async def create_order(
    telegram_id: int,
    api_id: int,
    service_id: int,
    service_name: str,
    link: str,
    quantity: int,
    price: int,
):
    async with SessionLocal() as session:

        order = Order(
            telegram_id=telegram_id,
            api_id=api_id,
            service_id=service_id,
            service_name=service_name,
            link=link,
            quantity=quantity,
            price=price,
            status="Pending",
        )

        session.add(order)

        await session.commit()

        await session.refresh(order)

        return order

async def get_order(
    order_id: int,
):
    async with SessionLocal() as session:

        return await session.get(
            Order,
            order_id,
        )


async def get_orders_by_user(
    telegram_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Order)
            .where(
                Order.telegram_id == telegram_id,
            )
            .order_by(
                Order.id.desc(),
            )
        )

        return result.scalars().all()

async def update_order_status(
    order_id: int,
    status: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            update(Order)
            .where(
                Order.id == order_id,
            )
            .values(
                status=status,
            )
        )

        await session.commit()

        return result.rowcount > 0


async def delete_order(
    order_id: int,
):
    async with SessionLocal() as session:

        result = await session.execute(
            delete(Order)
            .where(
                Order.id == order_id,
            )
        )

        await session.commit()

        return result.rowcount > 0


async def count_orders():
    async with SessionLocal() as session:

        result = await session.execute(
            select(Order)
        )

        return len(
            result.scalars().all()
        )


async def get_last_orders(
    limit: int = 20,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Order)
            .order_by(
                Order.id.desc(),
            )
            .limit(limit)
        )

        return result.scalars().all()

async def get_pending_orders():
    async with SessionLocal() as session:

        result = await session.execute(
            select(Order)
            .where(
                Order.status == "Pending"
            )
            .order_by(
                Order.id.asc(),
            )
        )

        return result.scalars().all()


async def get_completed_orders():
    async with SessionLocal() as session:

        result = await session.execute(
            select(Order)
            .where(
                Order.status == "Completed"
            )
            .order_by(
                Order.id.desc(),
            )
        )

        return result.scalars().all()


async def get_cancelled_orders():
    async with SessionLocal() as session:

        result = await session.execute(
            select(Order)
            .where(
                Order.status == "Cancelled"
            )
            .order_by(
                Order.id.desc(),
            )
        )

        return result.scalars().all()

async def update_api_order_id(
    order_id: int,
    api_order_id: str,
):
    async with SessionLocal() as session:

        await session.execute(
            update(Order)
            .where(
                Order.id == order_id,
            )
            .values(
                api_order_id=api_order_id,
            )
        )

        await session.commit()


async def update_order_progress(
    order_id: int,
    status: str,
    start_count: int,
    remains: int,
):
    async with SessionLocal() as session:

        await session.execute(
            update(Order)
            .where(
                Order.id == order_id,
            )
            .values(
                status=status,
                start_count=start_count,
                remains=remains,
            )
        )

        await session.commit()

from sqlalchemy import select


async def get_user_orders(
    telegram_id: int,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Order)
            .where(
                Order.telegram_id == telegram_id,
            )
            .order_by(
                Order.id.desc(),
            )
        )

        return result.scalars().all()

async def get_active_orders():
    async with SessionLocal() as session:
        result = await session.execute(
            select(Order)
            .where(
                Order.status.in_(
                    [
                        "Pending",
                        "Processing",
                        "Partial",
                    ]
                )
            )
            .order_by(
                Order.id.asc(),
            )
        )

        return result.scalars().all()

async def get_processing_orders():
    async with SessionLocal() as session:
        result = await session.execute(
            select(Order)
            .where(
                Order.status.in_(
                    [
                        "Pending",
                        "Processing",
                        "Partial",
                    ]
                )
            )
            .order_by(
                Order.id.asc(),
            )
        )

        return result.scalars().all()

from sqlalchemy import func


async def get_orders_statistics():
    async with SessionLocal() as session:

        total = await session.scalar(
            select(func.count()).select_from(Order)
        )

        pending = await session.scalar(
            select(func.count()).where(
                Order.status == "Pending"
            )
        )

        processing = await session.scalar(
            select(func.count()).where(
                Order.status.in_(
                    [
                        "Processing",
                        "Partial",
                    ]
                )
            )
        )

        completed = await session.scalar(
            select(func.count()).where(
                Order.status == "Completed"
            )
        )

        cancelled = await session.scalar(
            select(func.count()).where(
                Order.status.in_(
                    [
                        "Cancelled",
                        "Canceled",
                    ]
                )
            )
        )

        return {
            "total": total or 0,
            "pending": pending or 0,
            "processing": processing or 0,
            "completed": completed or 0,
            "cancelled": cancelled or 0,
        }

async def find_order(query: str):
    async with SessionLocal() as session:

        if query.isdigit():

            result = await session.execute(
                select(Order).where(
                    (Order.id == int(query))
                    | (Order.telegram_id == int(query))
                )
            )

            order = result.scalars().first()

            if order:
                return order

        result = await session.execute(
            select(Order).where(
                Order.api_order_id == query
            )
        )

        return result.scalars().first()

async def get_last_20_orders():
    async with SessionLocal() as session:

        result = await session.execute(
            select(Order)
            .order_by(Order.id.desc())
            .limit(20)
        )

        return result.scalars().all()

async def get_user_orders_count(
    telegram_id: int,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(func.count())
            .select_from(Order)
            .where(
                Order.telegram_id == telegram_id
            )
        )

        return result.scalar() or 0
