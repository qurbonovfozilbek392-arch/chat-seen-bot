from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def wallet_settings_menu():
    keyboard = [
        [
            KeyboardButton(text="🔄 Transfer"),
            KeyboardButton(text="💳 Hisob to'ldirish"),
        ],
        [
            KeyboardButton(text="💸 Minimal transfer"),
        ],
        [
            KeyboardButton(text="💰 Minimal top-up"),
            KeyboardButton(text="💰 Maksimal top-up"),
        ],
        [
            KeyboardButton(text="💳 Karta raqami"),
        ],
        [
            KeyboardButton(text="📝 To'lov izohi"),
        ],
        [
            KeyboardButton(text="📷 QR kod"),
        ],
        [
            KeyboardButton(text="💸 Komissiya"),
            KeyboardButton(text="🎁 Cashback"),
        ],
        [
            KeyboardButton(text="⬅️ Sozlamalar"),
        ],
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
    )
