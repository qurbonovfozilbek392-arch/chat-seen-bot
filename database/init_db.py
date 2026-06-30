from database.database import Base, engine

from database.models.user import User
from database.models.order import Order
from database.models.transaction import Transaction


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
