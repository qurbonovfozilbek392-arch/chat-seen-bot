from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


def main_menu(is_admin: bool = False):
    keyboard = [
        [
            KeyboardButton(text="📦 Xizmatlar"),
            KeyboardButton(text="⭐ Telegram xizmatlari"),
        ],
        [
            KeyboardButton(text="👑 Premium"),
            KeyboardButton(text="👤 Mening hisobim"),
        ],
        [
            KeyboardButton(text="👛 Wallet"),
            KeyboardButton(text="💰 Hisobni to'ldirish"),
        ],
        [
            KeyboardButton(text="📦 Buyurtmalarim"),
            KeyboardButton(text="🤝 Hamkorlik"),
        ],
        [
            KeyboardButton(text="📞 Qo'llab-quvvatlash"),
            KeyboardButton(text="📚 Qo'llanma"),
        ],
    ]

    if is_admin:
        keyboard.append(
            [
                KeyboardButton(text="🛠 Admin panel"),
            ]
        )

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
        is_persistent=True,
    )
