from sqlalchemy import select, func

from database.database import SessionLocal
from database.models.user import User
from database.models.transaction import Transaction


async def get_referral_count(telegram_id: int) -> int:
    async with SessionLocal() as session:
        result = await session.execute(
            select(func.count())
            .select_from(User)
            .where(User.invited_by == telegram_id)
        )

        return result.scalar() or 0


async def get_referral_bonus_total(user_id: int) -> int:
    async with SessionLocal() as session:
        result = await session.execute(
            select(func.sum(Transaction.amount)).where(
                Transaction.receiver_id == user_id,
                Transaction.type == "referral_bonus",
                Transaction.status == "success",
            )
        )

        return result.scalar() or 0
