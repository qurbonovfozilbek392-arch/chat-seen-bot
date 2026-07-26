from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def bot_settings_menu():
    keyboard = [
        [
            KeyboardButton(text="🟢 Texnik ishni yoqish"),
        ],
        [
            KeyboardButton(text="🔴 Texnik ishni o'chirish"),
        ],
        [
            KeyboardButton(text="📝 Texnik ish matni"),
        ],
        [
            KeyboardButton(text="⬅️ Sozlamalar"),
        ],
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
    )
