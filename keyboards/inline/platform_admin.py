from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def platform_list_keyboard(platforms):
    keyboard = []

    for platform in platforms:
        status = "🟢" if platform.is_active else "🔴"

        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{platform.icon} {platform.name} {status}",
                    callback_data=f"admin_platform:{platform.id}"
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="➕ Platforma qo'shish",
                callback_data="platform_add",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ SMM boshqaruvi",
                callback_data="back_smm",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
