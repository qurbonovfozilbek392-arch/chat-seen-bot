import logging

from aiogram import Bot

logger = logging.getLogger(__name__)


async def send_processing_message(
    bot: Bot,
    order,
):
    try:
        await bot.send_message(
            order.telegram_id,
            (
                "🔄 <b>Buyurtma yangilandi</b>\n\n"
                f"🆔 Buyurtma: <code>#{order.id}</code>\n"
                f"📦 {order.service_name}\n\n"
                "🚀 Buyurtmangiz bajarilish jarayoniga o'tdi."
            ),
        )
    except Exception:
        logger.exception(
            "Processing notification error"
        )


async def send_partial_message(
    bot: Bot,
    order,
):
    try:
        await bot.send_message(
            order.telegram_id,
            (
                "🟠 <b>Buyurtma qisman bajarildi</b>\n\n"
                f"🆔 Buyurtma: <code>#{order.id}</code>\n"
                f"📦 {order.service_name}\n\n"
                f"📈 Boshlangan: <b>{order.start_count}</b>\n"
                f"📉 Qolgan: <b>{order.remains}</b>"
            ),
        )
    except Exception:
        logger.exception(
            "Partial notification error"
        )


async def send_completed_message(
    bot: Bot,
    order,
):
    try:
        await bot.send_message(
            order.telegram_id,
            (
                "🎉 <b>Buyurtma muvaffaqiyatli yakunlandi</b>\n\n"

                "━━━━━━━━━━━━━━━━━━\n\n"

                f"🆔 <b>Buyurtma ID</b>\n"
                f"<code>#{order.id}</code>\n\n"

                f"📦 <b>Xizmat</b>\n"
                f"{order.service_name}\n\n"

                "📊 <b>Holati</b>\n"
                "🟢 Bajarildi\n\n"

                "━━━━━━━━━━━━━━━━━━\n\n"

                "✅ Buyurtmangiz muvaffaqiyatli va to'liq bajarildi.\n\n"

                "📦 Barcha buyurtmalaringiz holatini "
                "<b>📦 Buyurtmalarim</b> bo'limi orqali kuzatishingiz mumkin.\n\n"

                "Hurmat bilan,\n\n"

                "💙 <b>Chat Seen Bot ⚡️</b>\n\n"

                "👤 <b>Loyiha asoschisi</b>\n"
                "<b>Fozilbek Qurbonov</b>"
            ),
        )
    except Exception:
        logger.exception(
            "Completed notification error"
        )


async def send_cancelled_message(
    bot: Bot,
    order,
):
    try:
        await bot.send_message(
            order.telegram_id,
            (
                "❌ <b>Buyurtma bekor qilindi</b>\n\n"
                f"🆔 Buyurtma: <code>#{order.id}</code>\n"
                f"📦 {order.service_name}"
            ),
        )
    except Exception:
        logger.exception(
            "Cancelled notification error"
        )
