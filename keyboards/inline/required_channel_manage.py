from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def delete_channel_keyboard(chat_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🗑 O'chirish",
                    callback_data=f"delete_channel:{chat_id}",
                )
            ]
        ]
    )


def confirm_delete_channel_keyboard(chat_id: int):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="✅ Ha",
                    callback_data=f"confirm_delete_channel:{chat_id}",
                ),
                InlineKeyboardButton(
                    text="❌ Yo'q",
                    callback_data="cancel_delete_channel",
                ),
            ]
        ]
    )
