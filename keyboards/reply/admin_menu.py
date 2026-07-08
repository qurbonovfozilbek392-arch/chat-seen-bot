from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def admin_menu():
    keyboard = [
        [
            KeyboardButton(text="👥 Foydalanuvchilar"),
            KeyboardButton(text="📊 Statistika")
        ],
        [
            KeyboardButton(text="💼 Wallet"),
            KeyboardButton(text="📢 Xabar yuborish")
        ],
        [
            KeyboardButton(text="⚙️ Sozlamalar"),
            KeyboardButton(text="🔙 Asosiy menyu")
        ]
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )
