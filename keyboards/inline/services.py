from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def services_keyboard(
    api_id: int,
    category: str,
    services,
):
    keyboard = []

    keyboard.append(
        [
            InlineKeyboardButton(
                text="➕ Xizmat qo'shish",
                callback_data=f"service_add:{api_id}:{category}",
            )
        ]
    )

    for service in services:
        status = "🟢" if service.is_public else "🔴"

        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{status} {service.display_name or service.name}",
                    callback_data=f"service:{service.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Kategoriyalar",
                callback_data=f"api_categories:{api_id}",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
