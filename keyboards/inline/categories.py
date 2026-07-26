from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def categories_keyboard(
    platform_id: int,
    categories,
):
    keyboard = []

    for index, category in enumerate(categories):
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"📂 {category}",
                    callback_data=f"user_category:{platform_id}:{index}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Platformalar",
                callback_data="user_platforms",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
