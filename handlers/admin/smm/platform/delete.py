from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.platform_service import (
    delete_platform,
)

router = Router()


@router.callback_query(F.data.startswith("platform_delete:"))
async def platform_delete(callback: CallbackQuery):
    platform_id = int(
        callback.data.split(":")[1]
    )

    success = await delete_platform(
        platform_id,
    )

    if not success:
        await callback.answer(
            "❌ Platforma topilmadi.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        "✅ Platforma muvaffaqiyatli o'chirildi."
    )

    await callback.answer(
        "Platforma o'chirildi."
    )
