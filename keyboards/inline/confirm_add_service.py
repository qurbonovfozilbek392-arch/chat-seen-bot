from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def confirm_add_service_keyboard(
    api_id: int,
    service_id: int,
) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Qo'shish",
                    callback_data=f"service_confirm:{api_id}:{service_id}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Bekor qilish",
                    callback_data=f"api_detail:{api_id}",
                )
            ],
        ]
    )


def service_added_keyboard(api_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="➕ Yana xizmat qo'shish",
                    callback_data=f"add_more_service:{api_id}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="📦 API xizmatlari",
                    callback_data=f"api_services:{api_id}",
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ API ga qaytish",
                    callback_data=f"api_detail:{api_id}",
                )
            ],
        ]
    )
