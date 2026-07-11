from datetime import datetime

from sqlalchemy import select

from database.database import SessionLocal
from database.models.referral import Referral


async def complete_referral(referred_user_id: int):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Referral).where(
                Referral.referred_id == referred_user_id,
                Referral.status == "pending",
            )
        )

        referral = result.scalar_one_or_none()

        if referral is None:
            return None

        referral.status = "completed"
        referral.completed_at = datetime.utcnow()

        await session.commit()

        return referral
