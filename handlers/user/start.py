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
from services.referral_service import process_referral

router = Router()

@router.message(CommandStart())
async def start_handler(
    message: Message,
    command: CommandObject,
    bot: Bot,
):
    is_admin = message.from_user.id in ADMINS

    referrer_telegram_id = None

    if command.args and command.args.startswith("ref_"):
        try:
            referrer_telegram_id = int(
                command.args.replace("ref_", "")
            )
        except ValueError:
            referrer_telegram_id = None

    user = await get_or_create_user(
        telegram_id=message.from_user.id,
        full_name=message.from_user.full_name,
        username=message.from_user.username,
        is_admin=is_admin,
        invited_by=referrer_telegram_id,
    )

    if referrer_telegram_id:
        await process_referral(
            bot=bot,
            referrer_telegram_id=referrer_telegram_id,
            referred_telegram_id=message.from_user.id,
        )

    if await require_subscription(message):
        return

    if await require_subscription(message):
        return

    if not getattr(user, "language", None):
        await message.answer(
            "🌍 Tilni tanlang / Choose language / Выберите язык",
            reply_markup=language_menu(),
        )
        return

    lang = await get_language(message.from_user.id)

    text = get_text(lang, "welcome").format(
        name=message.from_user.full_name,
    )

    await message.answer(
        text,
        reply_markup=main_menu(is_admin),
    )
