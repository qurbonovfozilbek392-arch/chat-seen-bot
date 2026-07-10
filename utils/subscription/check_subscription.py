from aiogram.exceptions import TelegramBadRequest
from aiogram.types import User

from services.required_channel_service import get_channels


async def check_subscription(bot, user: User) -> bool:
    channels = await get_channels()

    if not channels:
        return True

    for channel in channels:
        try:
            member = await bot.get_chat_member(
                channel.chat_id,
                user.id,
            )

            if member.status in (
                "left",
                "kicked",
            ):
                return False

        except TelegramBadRequest:
            return False

    return True
