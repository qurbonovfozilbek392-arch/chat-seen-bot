from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def user_profile_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="💰 Balans"),
                KeyboardButton(text="⭐ Premium"),
            ],
            [
                KeyboardButton(text="🚫 Ban"),
                KeyboardButton(text="📦 Buyurtmalar"),
            ],
            [
                KeyboardButton(text="📜 Tranzaksiyalar"),
                KeyboardButton(text="👥 Referallar"),
            ],
            [
                KeyboardButton(text="⬅️ Foydalanuvchilar"),
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
