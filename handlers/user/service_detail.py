from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.service_service import get_service
from keyboards.inline.user_service_detail import (
    user_service_detail_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("user_service:")
)
async def service_detail(
    callback: CallbackQuery,
):
    data = callback.data.split(":")

    service_id = int(data[1])
    platform_id = int(data[2])
    category_index = int(data[3])

    service = await get_service(
        service_id,
    )

    if not service:
        await callback.answer(
            "❌ Xizmat topilmadi.",
            show_alert=True,
        )
        return

    description = ""

    if service.description:
        description = (
            "\n\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "📝 <b>Batafsil ma'lumot</b>\n\n"
            f"{service.description}"
        )

    text = (
        f"📦 <b>{service.display_name or service.name}</b>\n\n"
        f"🆔 ID: <code>{service.service_id}</code>\n"
        f"💰 Narxi: <b>{service.user_rate:,.0f} UZS</b>\n"
        f"📉 Minimal: <b>{service.min_order}</b>\n"
        f"📈 Maksimal: <b>{service.max_order}</b>\n"
        f"♻️ Refill: {'✅ Mavjud' if service.refill else '❌ Mavjud emas'}\n"
        f"🚀 DripFeed: {'✅ Mavjud' if service.dripfeed else '❌ Mavjud emas'}"
        f"{description}\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "💙 <b>Chat Seen Bot ⚡️</b>\n\n"
        "Hurmat bilan,\n"
        "<b>Fozil Qurbonov</b>\n"
        "<i>Founder & Developer</i>"
    )

    await callback.message.edit_text(
        text,
        reply_markup=user_service_detail_keyboard(
            service.id,
            platform_id,
            category_index,
        ),
        disable_web_page_preview=True,
    )

    await callback.answer()
