import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import BOT_TOKEN
from handlers.user.start import router as start_router
from handlers.user.profile import router as profile_router
from handlers.admin.panel import router as admin_router
from handlers.admin.back import router as back_router
from handlers.user.services import router as services_router
from handlers.user.language import router as language_router
from handlers.user.wallet import router as wallet_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

dp = Dispatcher()


async def main():
    from database.init_db import init_db

    await init_db()

    dp.include_router(start_router)
    dp.include_router(wallet_router)
    dp.include_router(language_router)
    dp.include_router(profile_router)
    dp.include_router(admin_router)
    dp.include_router(back_router)
    dp.include_router(services_router)

    logging.info("🗄 Database tayyor.")
    logging.info("🚀 Chat Seen Bot ishga tushdi...")

#    me = await bot.get_me()
 #   logging.info(f" _ ~V Bot: @{me.username}")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
