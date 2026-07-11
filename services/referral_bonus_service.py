from sqlalchemy import select

from database.database import SessionLocal
from database.models.system_setting import SystemSetting


async def get_referral_bonus() -> int:
    async with SessionLocal() as session:
        result = await session.execute(
            select(SystemSetting).where(
                SystemSetting.key == "referral_bonus"
            )
        )

        setting = result.scalar_one_or_none()

        if setting is None:
            return 0

        return int(setting.value)
