from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from services.required_channel_service import get_channels


async def required_subscription_keyboard():
    channels = await get_channels()

    keyboard = []

    for channel in channels:
        keyboard.append(
            [
                InlineKeyboardButton(
                    text=f"📢 {channel.title} ga qo'shilish",
                    url=f"https://t.me/{channel.username.lstrip('@')}",
                )
            ]
        )

    keyboard.append(
        [
            InlineKeyboardButton(
                text="✅ Tekshirish",
                callback_data="check_subscription",
            )
        ]
    )

    return InlineKeyboardMarkup(
        inline_keyboard=keyboard
    )
