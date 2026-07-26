from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def inactive_services_keyboard(
    api_id: int,
    services,
):
    keyboard = []

    for service in services:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=service.display_name or service.name,
                    callback_data=f"service:{service.id}",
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
