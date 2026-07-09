from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def topup_admin_keyboard(user_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Tasdiqlash",
                    callback_data=f"topup_accept:{user_id}",
                ),
                InlineKeyboardButton(
                    text="❌ Bekor qilish",
                    callback_data=f"topup_reject:{user_id}",
                ),
            ]
        ]
    )


