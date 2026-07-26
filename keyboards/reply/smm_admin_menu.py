from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def smm_admin_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="➕ Platforma qo'shish"),
                KeyboardButton(text="📋 Platformalar"),
            ],
            [
                KeyboardButton(text="➕ API qo'shish"),
                KeyboardButton(text="📋 API lar"),
            ],
            [
                KeyboardButton(text="➕ Bo'lim qo'shish"),
                KeyboardButton(text="📂 Bo'limlar"),
            ],
            [
                KeyboardButton(text="➕ Xizmat qo'shish"),
                KeyboardButton(text="🛠 Xizmatlar"),
            ],
            [
                KeyboardButton(text="⬅️ Admin panel"),
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
