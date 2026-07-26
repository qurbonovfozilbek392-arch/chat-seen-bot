from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def order_navigation_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="❌ Bekor qilish",
                    callback_data="order_cancel",
                )
            ]
        ]
    )

