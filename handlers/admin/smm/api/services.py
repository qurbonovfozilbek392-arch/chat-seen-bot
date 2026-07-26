from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.service_service import (
    get_inactive_services,
)

from keyboards.inline.inactive_services import (
    inactive_services_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("api_services:")
)
async def inactive_services(
    callback: CallbackQuery,
):
    api_id = int(
        callback.data.split(":")[1]
    )

    services = await get_inactive_services(
        api_id,
    )

    if not services:
        await callback.answer(
            "Sotuvga chiqmagan xizmatlar topilmadi.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        f"📦 <b>Sotuvga chiqmagan xizmatlar</b>\n\n"
        f"Jami: <b>{len(services)}</b>",
        reply_markup=inactive_services_keyboard(
            api_id,
            services,
        ),
    )

    await callback.answer()
