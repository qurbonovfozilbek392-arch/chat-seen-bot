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
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="➕ Balans qo'shish"),
                KeyboardButton(text="➖ Balans ayirish"),
            ],
            [
                KeyboardButton(text="♻️ Balansni o'rnatish"),
            ],
            [
                KeyboardButton(text="🔒 Walletni bloklash"),
                KeyboardButton(text="🔓 Walletni ochish"),
            ],
            [
                KeyboardButton(text="⬅️ Wallet menyu"),
            ],
        ],
        resize_keyboard=True,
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
