from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


def users_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="🔍 Foydalanuvchi qidirish",
                ),
            ],
            [
                KeyboardButton(
                    text="📄 So'nggi 20 foydalanuvchi",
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
