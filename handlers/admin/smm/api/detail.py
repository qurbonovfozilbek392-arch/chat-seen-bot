from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.api_service import get_api

from services.service_service import count_services

from keyboards.inline.api_detail import (
    api_detail_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("api_detail:"),
)
async def api_detail(
    callback: CallbackQuery,
):
    api_id = int(
        callback.data.split(":")[1]
    )

    api = await get_api(
        api_id,
    )

    services_count = await count_services(api.id)

    if not api:
        await callback.answer(
            "API topilmadi.",
            show_alert=True,
        )
        return

    status = (
        "🟢 Faol"
        if api.is_active
        else "🔴 Nofaol"
    )

    await callback.message.edit_text(
        f"🌐 <b>{api.name}</b>\n\n"
        f"🆔 ID: <b>{api.id}</b>\n"
        f"📊 Holati: <b>{status}</b>\n"
        f"💰 Balans: <b>{api.balance}</b> {api.currency}\n"
        f"💱 Valyuta: <b>{api.currency}</b>\n"
        f"📦 Xizmatlar: <b>{services_count}</b>\n\n"
        "Kerakli amalni tanlang.",
        reply_markup=api_detail_keyboard(
            api.id,
            api.is_active,
        ),
    )

    await callback.answer()
