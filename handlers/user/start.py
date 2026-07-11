from aiogram import Bot, Router
from aiogram.filters import CommandStart, CommandObject
from aiogram.types import Message

from config import ADMINS

from handlers.user.required_subscription import require_subscription

from keyboards.reply.language import language_menu
from keyboards.reply.main_menu import main_menu

from languages.loader import get_text

from services.language_service import get_language
from services.user_service import get_or_create_user

from services.user_service import (
    get_or_create_user,
    update_invited_by,
)

router = Router()


@router.message(CommandStart())
async def start_handler(
    message: Message,
    command: CommandObject,
    bot: Bot,
):
    is_admin = message.from_user.id in ADMINS

    # Foydalanuvchini yaratish yoki olish
    user = await get_or_create_user(
        telegram_id=message.from_user.id,
        full_name=message.from_user.full_name,
        username=message.from_user.username,
        is_admin=is_admin,
        invited_by=None,
    )

    # Referal ID ni faqat saqlab qo'yamiz
    if (
        command.args
        and command.args.startswith("ref_")
    ):
        try:
            referrer_telegram_id = int(
                command.args.replace(
                    "ref_",
                    "",
                )
            )

            if (
                referrer_telegram_id
                != message.from_user.id
                and user.invited_by is None
            ):
                await update_invited_by(
                telegram_id=message.from_user.id,
                invited_by=referrer_telegram_id,
                )

        except ValueError:
            pass

    # Majburiy obuna
    if await require_subscription(message):
        return

    # Til tanlanmagan bo'lsa
    if not user.registration_completed:
        await message.answer(
            "🌍 Tilni tanlang / Choose language / Выберите язык",
            reply_markup=language_menu(),
        )
        return

    # Til
    lang = await get_language(
        message.from_user.id,
    )

    # Xush kelibsiz
    await message.answer(
        get_text(
            lang,
            "welcome",
        ).format(
            name=message.from_user.full_name,
        ),
        reply_markup=main_menu(
            is_admin,
        ),
    )
