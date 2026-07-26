from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.platform_service import get_platform

from keyboards.inline.platform_detail import (
    platform_detail_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("admin_platform:")
)
async def platform_detail(callback: CallbackQuery):
    platform_id = int(callback.data.split(":")[1])

    platform = await get_platform(platform_id)

    if not platform:
        await callback.answer(
            "❌ Platforma topilmadi.",
            show_alert=True,
        )
        return

    status = (
        "🟢 Faol"
        if platform.is_active
        else "🔴 Nofaol"
    )

    await callback.message.edit_text(
        f"{platform.icon} <b>{platform.name}</b>\n\n"
        f"🆔 ID: <b>{platform.id}</b>\n"
        f"📊 Holati: <b>{status}</b>\n\n"
        "Kerakli amalni tanlang.",
        reply_markup=platform_detail_keyboard(
            platform.id,
            platform.is_active,
        ),
    )

    await callback.answer()
