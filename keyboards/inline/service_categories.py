from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def service_categories_keyboard(
    api_id: int,
    categories: list[str],
):
    keyboard = []

    for index, category in enumerate(categories):
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"📂 {category}",
                    callback_data=f"services:{api_id}:{index}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ API",
                callback_data=f"api_detail:{api_id}",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
