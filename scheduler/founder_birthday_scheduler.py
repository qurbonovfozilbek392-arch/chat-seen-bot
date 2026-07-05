import asyncio
from datetime import datetime

from aiogram import Bot
from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User
from config.events import (
    FOUNDER_BIRTHDAY_MONTH,
    FOUNDER_BIRTHDAY_DAY,
    FOUNDER_BIRTHDAY_HOUR,
    OFFICIAL_CHANNEL,
)


async def founder_birthday_scheduler(bot: Bot):
    while True:
        now = datetime.now()

        if (
            now.month == FOUNDER_BIRTHDAY_MONTH
            and now.day == FOUNDER_BIRTHDAY_DAY
            and now.hour == FOUNDER_BIRTHDAY_HOUR
            and now.minute == 0
            and 0 <= now.second <= 10
        ):
            pass

        await asyncio.sleep(10)
