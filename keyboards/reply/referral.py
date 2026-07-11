from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def referral_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="📤 Havolani ulashish"),
            ],
            [
                KeyboardButton(text="📜 Tarix"),
            ],
            [
                KeyboardButton(text="🔙 Orqaga"),
            ],
        ],
        resize_keyboard=True,
    )


def share_referral_keyboard(user_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📤 Do'stga ulashish",
                    switch_inline_query=f"https://t.me/chatseenuzzbot?start=ref_{user_id}",
                )
            ]
        ]
    )
