from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def settings_menu():
    keyboard = [
        [
            KeyboardButton(text="💼 Wallet sozlamalari"),
        ],
        [
            KeyboardButton(text="👑 Premium sozlamalari"),
        ],
        [
            KeyboardButton(text="🎁 Bonus sozlamalari"),
        ],
        [
            KeyboardButton(text="🤖 Bot sozlamalari"),
        ],
        [
            KeyboardButton(text="⬅️ Admin panel"),
        ],
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
    )
