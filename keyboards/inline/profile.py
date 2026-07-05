from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def profile_keyboard(has_birth_date: bool):
    if has_birth_date:
        return InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="ℹ️ Tug'ilgan sana o'rnatilgan",
                        callback_data="birthday_exists",
                    )
                ]
            ]
        )

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🎂 Tug'ilgan sanani kiritish",
                    callback_data="set_birth_date",
                )
            ]
        ]
    )
