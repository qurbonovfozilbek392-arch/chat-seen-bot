from database.database import Base, engine

from database.models.user import User
from database.models.order import Order
from database.models.transaction import Transaction

from database.models.system_setting import SystemSetting

from database.models.topup_request import TopUpRequest
from database.models.required_channel import RequiredChannel

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
