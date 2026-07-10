from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def confirm_required_channel_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Tasdiqlash",
                    callback_data="confirm_required_channel",
                )
            ],
            [
                InlineKeyboardButton(
                    text="❌ Bekor qilish",
                    callback_data="cancel_required_channel",
                )
            ],
        ]
    )
