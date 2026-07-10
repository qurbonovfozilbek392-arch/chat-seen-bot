from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from config import ADMINS
from keyboards.reply.language import language_menu
from keyboards.reply.main_menu import main_menu
from languages.loader import get_text
from services.language_service import get_language
from services.user_service import get_or_create_user
from handlers.user.required_subscription import (
    require_subscription,
)

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    is_admin = message.from_user.id in ADMINS

    user = await get_or_create_user(
        telegram_id=message.from_user.id,
        full_name=message.from_user.full_name,
        username=message.from_user.username,
        is_admin=is_admin,
    )

    if await require_subscription(message):
        return

    # Agar til hali tanlanmagan bo'lsa
    if not getattr(user, "language", None):
        await message.answer(
            "🌍 Tilni tanlang / Choose language / Выберите язык",
            reply_markup=language_menu(),
        )
        return

    lang = await get_language(message.from_user.id)

    text = get_text(lang, "welcome").format(
        name=message.from_user.full_name
    )

    await message.answer(
        text,
        reply_markup=main_menu(is_admin),
    )
