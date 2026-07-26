import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import BOT_TOKEN
from services.settings_service import (
    create_default_settings,
)
from scheduler.birthday_scheduler import birthday_scheduler

# User
from handlers.user.start import router as start_router
from handlers.user.language import router as language_router
from handlers.user.profile import router as profile_router
from handlers.user.birthday import router as birthday_router
from handlers.user.services import router as services_router
from handlers.user.wallet import router as wallet_router
from handlers.user.platforms import router as user_platforms_router
from handlers.user.categories import router as user_categories_router
from handlers.user.service_detail import router as user_service_detail_router
from handlers.user.back_navigation import (
    router as back_navigation_router,
)
from handlers.user.order import router as order_router
from handlers.user.my_orders import (
    router as my_orders_router,
)
from handlers.user.order_detail import router as order_detail_router
from handlers.user.order_navigation import router as order_navigation_router
from handlers.user.close import router as close_router

# Wallet v2
from handlers.user.wallet_handlers.transfer import router as wallet_transfer_router
from handlers.user.wallet_handlers.topup import router as wallet_topup_router
from handlers.user.wallet_handlers.history import router as wallet_history_router

from handlers.user.telegram_services import (
    router as telegram_services_router,
)

from handlers.user.required_subscription import (
    router as required_subscription_router,
)

# Admin
from handlers.admin.panel import router as admin_router
from handlers.admin.orders import (
    router as orders_router,
)

from handlers.admin.users import (
    router as users_router,
)

from handlers.admin.back import router as back_router
from handlers.admin.wallet import router as admin_wallet_router
from handlers.admin.settings.menu import (
    router as settings_router,
)

from handlers.admin.settings.wallet import (
    router as wallet_settings_router,
)

from handlers.admin.settings.bot_settings import (
    router as bot_settings_router,
)

from handlers.admin.topup import router as admin_topup_router
from handlers.admin.required_channel import (
    router as required_channel_router,
)

from handlers.admin.smm.menu import (
    router as smm_menu_router,
)

from handlers.admin.smm.platform import (
    router as platform_router,
)

from handlers.admin.smm.api import (
    router as api_router,
)

from scheduler.order_scheduler import order_scheduler
from middlewares.maintenance import MaintenanceMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
)

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)

dp = Dispatcher()

dp.message.middleware(MaintenanceMiddleware())
dp.callback_query.middleware(MaintenanceMiddleware())

async def main():
    from database.init_db import init_db

    await init_db()
    await create_default_settings()

    birthday_task = asyncio.create_task(
        birthday_scheduler(bot)
    )

    order_task = asyncio.create_task(
        order_scheduler(bot)
    )

    # Asosiy routerlar
    dp.include_router(start_router)
    dp.include_router(language_router)
    dp.include_router(profile_router)
    dp.include_router(birthday_router)
    dp.include_router(services_router)
    dp.include_router(user_platforms_router)
    dp.include_router(user_categories_router)
    dp.include_router(user_service_detail_router)
    dp.include_router(back_navigation_router)
    dp.include_router(order_router)
    dp.include_router(my_orders_router)
    dp.include_router(order_detail_router)
    dp.include_router(order_navigation_router)
    dp.include_router(telegram_services_router)
    dp.include_router(close_router)

    # Admin
    dp.include_router(admin_router)
    dp.include_router(orders_router)
    dp.include_router(users_router)
    dp.include_router(back_router)
    dp.include_router(smm_menu_router)
    dp.include_router(platform_router)
    dp.include_router(api_router)
    dp.include_router(admin_wallet_router)
    dp.include_router(wallet_router)
    dp.include_router(settings_router)
    dp.include_router(wallet_settings_router)
    dp.include_router(bot_settings_router)
    dp.include_router(admin_topup_router)
    dp.include_router(required_channel_router)

    # Wallet v2
    dp.include_router(wallet_transfer_router)
    dp.include_router(wallet_topup_router)
    dp.include_router(wallet_history_router)
 #   dp.include_router(required_subscription_router)

    logging.info("🗄 Database tayyor.")
    logging.info("🚀 Chat Seen Bot ishga tushdi...")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
