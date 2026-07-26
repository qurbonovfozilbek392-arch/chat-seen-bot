from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def user_service_detail_keyboard(
    service_id: int,
    platform_id: int,
    category_index: int,
):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🛒 Buyurtma berish",
                    callback_data=(
                        f"order:{service_id}:"
                        f"{platform_id}:{category_index}"
                    )
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Orqaga",
                    callback_data=(
                        f"user_back_services:"
                        f"{platform_id}:{category_index}"
                    ),
                )
            ],
        ]
    )
