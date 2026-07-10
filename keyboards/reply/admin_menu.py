from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def admin_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="👥 Foydalanuvchilar"),
                KeyboardButton(text="📊 Statistika"),
            ],
            [
                KeyboardButton(text="💼 Wallet"),
                KeyboardButton(text="📡 Majburiy obuna"),
            ],
            [
                KeyboardButton(text="⚙️ Sozlamalar"),
                KeyboardButton(text="📢 Xabar yuborish"),
            ],
            [
                KeyboardButton(text="🔙 Asosiy menyu"),
            ],
        ],
        resize_keyboard=True,
    )
