from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
)


def api_admin_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="➕ API qo'shish",
                )
            ],
            [
                KeyboardButton(
                    text="📋 API lar",
                )
            ],
            [
                KeyboardButton(
                    text="🔄 API sinxronlash",
                ),
            ],
            [
                KeyboardButton(
                    text="💰 API balans",
                ),
            ],
            [
                KeyboardButton(
                    text="⬅️ SMM boshqaruvi",
                )
            ],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
