import asyncio
import logging

from aiogram import Bot

from services.order_service import get_processing_orders
from services.order_status_service import refresh_order
from services.order_notification_service import (
    send_processing_message,
    send_partial_message,
    send_completed_message,
    send_cancelled_message,
)

logger = logging.getLogger(__name__)


CHECK_INTERVAL = 15


async def order_scheduler(bot: Bot):
    logger.info("📦 Order Scheduler ishga tushdi.")

    while True:

        try:

            orders = await get_processing_orders()

            if orders:
                logger.info(
                    "📦 Tekshirilayotgan buyurtmalar: %s",
                    len(orders),
                )

            for order in orders:

                try:

                    result = await refresh_order(
                        order.id,
                    )

                    if result is None:
                        continue

                    if not result["changed"]:
                        continue

                    updated_order = result["order"]
                    status = result["new_status"]

                    logger.info(
                        "📦 Order #%s -> %s",
                        updated_order.id,
                        status,
                    )

                    if status == "Processing":
                        await send_processing_message(
                            bot,
                            updated_order,
                        )

                    elif status == "Partial":
                        await send_partial_message(
                            bot,
                            updated_order,
                        )

                    elif status == "Completed":
                        await send_completed_message(
                            bot,
                            updated_order,
                        )

                    elif status == "Cancelled":
                        await send_cancelled_message(
                            bot,
                            updated_order,
                        )

                except Exception:

                    logger.exception(
                        "❌ Buyurtma #%s tekshirishda xato.",
                        order.id,
                    )

        except Exception:

            logger.exception(
                "❌ Order Scheduler xatosi."
            )

        await asyncio.sleep(
            CHECK_INTERVAL,
        )
