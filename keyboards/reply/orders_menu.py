from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


def orders_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="🔍 Buyurtma qidirish",
                ),
            ],
            [
                KeyboardButton(
                    text="📄 So'nggi 20 buyurtma",
                ),
            ],
            [
                KeyboardButton(
                    text="⬅️ Admin panel",
                ),
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
