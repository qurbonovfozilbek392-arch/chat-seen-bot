from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def add_service_keyboard(
    api_id: int,
    service_id: int,
):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Qo'shish",
                    callback_data=f"service_save:{api_id}:{service_id}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Bekor qilish",
                    callback_data=f"services_back:{api_id}",
                )
            ],
        ]
    )
