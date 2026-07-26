from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def platforms_keyboard(platforms):
    keyboard = []

    for platform in platforms:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{platform.icon} {platform.name}",
                    callback_data=f"platform:{platform.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="❌ Yopish",
                callback_data="close",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
