from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.platform_service import (
    get_platform,
    update_platform_status,
)

from keyboards.inline.platform_detail import (
    platform_detail_keyboard,
)

router = Router()


@router.callback_query(F.data.startswith("platform_disable:"))
async def disable_platform(callback: CallbackQuery):
    platform_id = int(
        callback.data.split(":")[1]
    )

    await update_platform_status(
        platform_id,
        False,
    )

    platform = await get_platform(
        platform_id,
    )

    await callback.message.edit_text(
        f"{platform.icon} <b>{platform.name}</b>\n\n"
        f"🆔 ID: <b>{platform.id}</b>\n"
        f"📊 Holati: <b>🔴 Nofaol</b>\n\n"
        "Kerakli amalni tanlang.",
        reply_markup=platform_detail_keyboard(
            platform.id,
            platform.is_active,
        ),
    )

    await callback.answer(
        "Platforma o'chirildi."
    )


@router.callback_query(F.data.startswith("platform_enable:"))
async def enable_platform(callback: CallbackQuery):
    platform_id = int(
        callback.data.split(":")[1]
    )

    await update_platform_status(
        platform_id,
        True,
    )

    platform = await get_platform(
        platform_id,
    )

    await callback.message.edit_text(
        f"{platform.icon} <b>{platform.name}</b>\n\n"
        f"🆔 ID: <b>{platform.id}</b>\n"
        f"📊 Holati: <b>🟢 Faol</b>\n\n"
        "Kerakli amalni tanlang.",
        reply_markup=platform_detail_keyboard(
            platform.id,
            platform.is_active,
        ),
    )

    await callback.answer(
        "Platforma yoqildi."
    )
