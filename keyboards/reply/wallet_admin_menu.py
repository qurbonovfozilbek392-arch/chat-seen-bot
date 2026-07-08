from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def wallet_admin_menu():
    keyboard = [
        [
            KeyboardButton(text="🔍 Wallet qidirish"),
        ],
        [
            KeyboardButton(text="⬅️ Admin panel"),
        ]
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )


def wallet_actions_menu():
    keyboard = [
        [
            KeyboardButton(text="➕ Balans qo'shish"),
            KeyboardButton(text="➖ Balans ayirish"),
        ],
        [
            KeyboardButton(text="♻️ Balansni o'rnatish"),
        ],
        [
            KeyboardButton(text="⬅️ Wallet menyu"),
        ]
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )

def wallet_confirm_menu():
    keyboard = [
        [
            KeyboardButton(text="✅ Tasdiqlash"),
            KeyboardButton(text="❌ Bekor qilish"),
        ]
    ]

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True,
    )
