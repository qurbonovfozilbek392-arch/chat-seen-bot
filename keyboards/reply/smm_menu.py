from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def smm_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📱 Telegram"),
                KeyboardButton(text="📷 Instagram"),
            ],
            [
                KeyboardButton(text="🎵 TikTok"),
                KeyboardButton(text="▶️ YouTube"),
            ],
            [
                KeyboardButton(text="📘 Facebook"),
                KeyboardButton(text="🧵 Threads"),
            ],
            [
                KeyboardButton(text="❌ X"),
                KeyboardButton(text="🆓 Tekin xizmatlar"),
            ],
            [
                KeyboardButton(text="📦 Buyurtmalarim"),
            ],
            [
                KeyboardButton(text="⬅️ Asosiy menyu"),
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
