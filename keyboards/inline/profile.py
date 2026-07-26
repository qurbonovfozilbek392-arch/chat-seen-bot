from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def profile_keyboard(has_birth_date: bool):

    birthday_button = (
        InlineKeyboardButton(
            text="🎂 Tug'ilgan sana o'rnatilgan",
            callback_data="birthday_exists",
        )
        if has_birth_date
        else InlineKeyboardButton(
            text="🎂 Tug'ilgan sanani kiritish",
            callback_data="set_birth_date",
        )
    )

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📦 Buyurtmalarim",
                    callback_data="orders_home",
                )
            ],
            [
                birthday_button,
            ],
            [
                InlineKeyboardButton(
                    text="🏠 Bosh menyu",
                    callback_data="orders_home",
                )
            ],
        ]
    )
