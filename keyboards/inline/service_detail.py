from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def service_detail_keyboard(
    service_id: int,
    is_public: bool,
):
    if is_public:
        publish_button = InlineKeyboardButton(
            text="🔴 Sotuvdan olish",
            callback_data=f"service_unpublish:{service_id}",
        )
    else:
        publish_button = InlineKeyboardButton(
            text="🟢 Sotuvga chiqarish",
            callback_data=f"service_publish:{service_id}",
        )

    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="💰 Narxni o'zgartirish",
                    callback_data=f"service_price:{service_id}",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="✏️ Nomini o'zgartirish",
                    callback_data=f"service_name:{service_id}",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="📝 Tavsif",
                    callback_data=f"service_description:{service_id}",
                ),
             ],
             [
                InlineKeyboardButton(
                    text="📝 Tavsif yozish",
                    callback_data=f"service_description:{service_id}",
                ),
            ],
            [
                publish_button,
            ],
            [
                InlineKeyboardButton(
                    text="🔄 API bilan yangilash",
                    callback_data=f"service_refresh:{service_id}",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🔢 Tartibini o'zgartirish",
                    callback_data=f"service_sort:{service_id}",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Ortga",
                    callback_data="api_list",
                ),
            ],
        ]
    )
