from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def platform_detail_keyboard(
    platform_id: int,
    is_active: bool,
):
    keyboard = []

    keyboard.append(
        [
            InlineKeyboardButton(
                text="✏️ Tahrirlash",
                callback_data=f"platform_edit:{platform_id}",
            )
        ]
    )

    if is_active:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="🔴 Faolsizlantirish",
                    callback_data=f"platform_disable:{platform_id}",
                )
            ]
        )
    else:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="🟢 Faollashtirish",
                    callback_data=f"platform_enable:{platform_id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="🗑 O'chirish",
                callback_data=f"platform_delete:{platform_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ Platformalar",
                callback_data="platform_list",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
