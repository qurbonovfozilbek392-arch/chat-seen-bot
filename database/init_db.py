from database.database import Base, engine

from database.models.user import User
from database.models.order import Order
from database.models.transaction import Transaction

from database.models.system_setting import SystemSetting

from database.models.topup_request import TopUpRequest
from database.models.required_channel import RequiredChannel

from database.models.platform import Platform
from database.models.category import Category
from database.models.service import Service
from database.models.api_account import ApiAccount

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
