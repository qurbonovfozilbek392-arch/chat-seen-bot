from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def user_orders_keyboard(orders):
    keyboard = []

    status_map = {
        "Pending": "🟡",
        "Processing": "🔵",
        "In progress": "🔵",
        "Completed": "🟢",
        "Partial": "🟠",
        "Cancelled": "❌",
    }

    for order in orders:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=(
                        f"{status_map.get(order.status,'⚪')} "
                        f"Buyurtma #{order.id}"
                    ),
                    callback_data=f"user_order:{order.id}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="🔄 Yangilash",
                callback_data="orders_refresh",
            )
        ]
    )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="🏠 Bosh menyu",
                callback_data="orders_home",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard,
    )
