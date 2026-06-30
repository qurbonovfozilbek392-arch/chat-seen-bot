from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def language_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🇺🇿 O'zbekcha"),
                KeyboardButton(text="🇬🇧 English"),
            ],
            [
                KeyboardButton(text="🇷🇺 Русский"),
            ],
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )
