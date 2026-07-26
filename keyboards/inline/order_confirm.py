from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def order_confirm_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Tasdiqlash",
                    callback_data="order_confirm",
                ),
                InlineKeyboardButton(
                    text="❌ Bekor qilish",
                    callback_data="order_cancel",
                ),
            ]
        ]
    )
