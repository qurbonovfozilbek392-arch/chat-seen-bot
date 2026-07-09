from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def wallet_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="💸 Pul yuborish"),
                KeyboardButton(text="💰 Hisobni to'ldirish"),
            ],
            [
                KeyboardButton(text="📜 Tarix"),
                KeyboardButton(text="🔐 PIN yaratish"),
            ],
            [
                KeyboardButton(text="🔄 PIN o'zgartirish"),
                KeyboardButton(text="⬅️ Orqaga"),
            ],
        ],
        resize_keyboard=True,
    )
