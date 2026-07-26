from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery

from config import ADMINS
from services.settings_service import get_bool, get_setting


class MaintenanceMiddleware(BaseMiddleware):

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:

        user = None

        if isinstance(event, Message):
            user = event.from_user

        elif isinstance(event, CallbackQuery):
            user = event.from_user

        if user is None:
            return await handler(event, data)

        if user.id in ADMINS:
            return await handler(event, data)

        maintenance = await get_bool(
            "maintenance_mode",
            False,
        )

        if not maintenance:
            return await handler(event, data)

        title = await get_setting(
            "maintenance_title",
            "🛠 Texnik ishlar",
        )

        text = await get_setting(
            "maintenance_text",
            "Bot vaqtincha ishlamayapti.",
        )

        message = (
            f"{title}\n\n"
            f"{text}\n\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "💙 Chat Seen Bot ⚡️"
        )

        if isinstance(event, Message):
            await event.answer(message)
            return

        if isinstance(event, CallbackQuery):
            await event.answer(
                "Botda texnik ishlar olib borilmoqda.",
                show_alert=True,
            )
            return

        return await handler(event, data)
