from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.service_service import (
    get_categories,
    get_public_services,
)

from keyboards.inline.services import (
    services_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("services:")
)
async def services_by_category(
    callback: CallbackQuery,
):
    _, api_id, index = callback.data.split(":")

    api_id = int(api_id)
    index = int(index)

    categories = await get_categories(api_id)

    if index >= len(categories):
        await callback.answer(
            "Kategoriya topilmadi.",
            show_alert=True,
        )
        return

    category = categories[index]

    services = await get_public_services(
        api_id,
        category,
    )

    await callback.message.edit_text(
        f"📂 <b>{category}</b>\n\n"
        f"Jami xizmatlar: <b>{len(services)}</b>",
        reply_markup=services_keyboard(
            api_id,
            category,
            services,
        ),
    )

    await callback.answer()
