from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def api_list_keyboard(apis):
    keyboard = []

    for api in apis:
        status = "🟢" if api.is_active else "🔴"

        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"{status} {api.name}",
                    callback_data=f"api_detail:{api.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="➕ API qo'shish",
                callback_data="api_add",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ SMM boshqaruvi",
                callback_data="smm_panel",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
