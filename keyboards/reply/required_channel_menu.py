from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def required_channel_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="➕ Kanal qo'shish"),
                KeyboardButton(text="📋 Kanallar"),
            ],
            [
                KeyboardButton(text="⬅️ Admin panel"),
            ],
        ],
        resize_keyboard=True,
    )
