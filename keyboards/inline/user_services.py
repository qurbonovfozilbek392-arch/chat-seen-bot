from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def user_services_keyboard(
    platform_id: int,
    category_index: int,
    services,
):
    keyboard = []

    for service in services:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=service.display_name or service.name,
                    callback_data=(
                        f"user_service:{service.id}:"
                        f"{platform_id}:{category_index}"
                    ),
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Platformalar",
                callback_data=f"user_back_categories:{platform_id}",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
