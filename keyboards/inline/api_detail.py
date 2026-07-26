from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def api_detail_keyboard(
    api_id: int,
    is_active: bool,
):
    keyboard = []

    keyboard.append(
        [
            InlineKeyboardButton(
                text="✏️ Tahrirlash",
                callback_data=f"api_edit:{api_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="📂 Kategoriyalar",
                callback_data=f"api_categories:{api_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="📦 Xizmatlar",
                callback_data=f"api_services:{api_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="➕ Xizmat qo'shish",
                callback_data=f"service_add:{api_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="🧪 Test",
                callback_data=f"api_test:{api_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="💰 Balans",
                callback_data=f"api_balance:{api_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="🔄 Sinxronlash",
                callback_data=f"api_sync:{api_id}",
            )
        ]
    )

    if is_active:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="🔴 Faolsizlantirish",
                    callback_data=f"api_disable:{api_id}",
                )
            ]
        )
    else:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text="🟢 Faollashtirish",
                    callback_data=f"api_enable:{api_id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="🗑 O'chirish",
                callback_data=f"api_delete:{api_id}",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="⬅️ API lar",
                callback_data="api_list",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
