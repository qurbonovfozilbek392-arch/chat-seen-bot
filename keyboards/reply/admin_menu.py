from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def admin_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📦 SMM boshqaruvi"),
                KeyboardButton(text="⭐ Telegram xizmatlari"),
            ],
            [
                KeyboardButton(text="📋 Buyurtmalar"),
                KeyboardButton(text="👥 Foydalanuvchilar"),
            ],
            [
                KeyboardButton(text="💼 Wallet boshqaruvi"),
                KeyboardButton(text="💳 To'lovlar"),
            ],
            [
                KeyboardButton(text="🔌 API boshqaruvi"),
                KeyboardButton(text="📡 Majburiy obuna"),
            ],
            [
                KeyboardButton(text="🎟 Promokodlar"),
                KeyboardButton(text="📢 Reklama markazi"),
            ],
            [
                KeyboardButton(text="📨 Murojaatlar"),
                KeyboardButton(text="📊 Statistika"),
            ],
            [
                KeyboardButton(text="⚙️ Sozlamalar"),
                KeyboardButton(text="🛡 Xavfsizlik"),
            ],
            [
                KeyboardButton(text="🤖 Avtomatlashtirish"),
            ],
            [
                KeyboardButton(text="🔙 Asosiy menyu"),
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
