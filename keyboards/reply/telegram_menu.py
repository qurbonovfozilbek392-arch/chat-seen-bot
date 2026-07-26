from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def telegram_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="👥 Obunachilar"),
                KeyboardButton(text="👀 Ko'rishlar"),
            ],
            [
                KeyboardButton(text="👍 Layklar"),
                KeyboardButton(text="❤️ Reaksiyalar"),
            ],
            [
                KeyboardButton(text="💬 Izohlar"),
                KeyboardButton(text="📊 Ovoz berish"),
            ],
            [
                KeyboardButton(text="⬅️ Platformalar"),
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
