from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def wallet_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🔐 PIN yaratish"),
                KeyboardButton(text="🔄 PIN o'zgartirish"),
            ],
            [
                KeyboardButton(text="💸 Pul yuborish"),
                KeyboardButton(text="📜 Tarix"),
            ],
            [
                KeyboardButton(text="⬅️ Orqaga"),
            ],
        ],
        resize_keyboard=True,
    )
