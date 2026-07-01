import random
import string

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User


async def generate_wallet_id() -> str:
    chars = string.ascii_uppercase + string.digits

    while True:
        wallet_id = "CS" + "".join(
            random.choice(chars) for _ in range(8)
        )

        async with SessionLocal() as session:
            result = await session.execute(
                select(User).where(User.wallet_id == wallet_id)
            )

            if result.scalar_one_or_none() is None:
                return wallet_id
