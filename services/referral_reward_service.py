from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User

from services.referral_bonus_service import get_referral_bonus


async def reward_referrer(referrer_id: int) -> int:
    bonus = await get_referral_bonus()

    if bonus <= 0:
        return 0

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.id == referrer_id
            )
        )

        referrer = result.scalar_one_or_none()

        if referrer is None:
            return 0

        referrer.balance += bonus

        await session.commit()

        return bonus
