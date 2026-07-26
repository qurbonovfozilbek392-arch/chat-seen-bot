from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)


def order_detail_keyboard(order_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🔄 Yangilash",
                    callback_data=f"order_refresh:{order_id}",
                ),
            ],
            [
                InlineKeyboardButton(
                    text="📦 Buyurtmalarim",
                    callback_data="orders_back",
                ),
                InlineKeyboardButton(
                    text="🏠 Bosh menyu",
                    callback_data="orders_home",
                ),
            ],
        ]
    )
