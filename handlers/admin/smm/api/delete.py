from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.api_service import delete_api
from services.service_service import clear_api_services

router = Router()


@router.callback_query(F.data.startswith("api_delete:"))
async def api_delete(callback: CallbackQuery):
    api_id = int(callback.data.split(":")[1])

    # API ga tegishli barcha xizmatlarni o'chirish
    await clear_api_services(api_id)

    # API ni o'chirish
    ok = await delete_api(api_id)

    if not ok:
        await callback.answer(
            "❌ API topilmadi.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        "✅ API muvaffaqiyatli o'chirildi."
    )

    await callback.answer()
