from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def telegram_services_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="⭐ Telegram Stars"),
                KeyboardButton(text="👑 Telegram Premium"),
            ],
            [
                KeyboardButton(text="🎁 Telegram Gifts"),
                KeyboardButton(text="📱 Telegram raqamlari"),
            ],
            [
                KeyboardButton(text="⬅️ Xizmatlar"),
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
