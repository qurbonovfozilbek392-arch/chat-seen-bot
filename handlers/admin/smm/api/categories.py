from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.service_service import get_categories

from keyboards.inline.service_categories import (
    service_categories_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("api_categories:")
)
async def api_categories(
    callback: CallbackQuery,
):
    api_id = int(
        callback.data.split(":")[1]
    )

    categories = await get_categories(api_id)

    if not categories:
        await callback.answer(
            "Kategoriyalar topilmadi.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        "📂 <b>Kategoriyalar</b>\n\n"
        "Kerakli kategoriyani tanlang.",
        reply_markup=service_categories_keyboard(
            api_id,
            categories,
        ),
    )

    await callback.answer()
