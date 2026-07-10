from aiogram import Router, F
from aiogram.types import CallbackQuery

from config import ADMINS

from keyboards.reply.main_menu import main_menu
from keyboards.inline.required_subscription import (
    required_subscription_keyboard,
)

from utils.subscription.check_subscription import (
    check_subscription,
)

from services.language_service import get_language
from languages.loader import get_text

router = Router()


async def send_subscription_message(callback: CallbackQuery):
    lang = await get_language(callback.from_user.id)

    await callback.message.edit_text(
        get_text(lang, "force_subscribe"),
        reply_markup=await required_subscription_keyboard(),
    )


@router.callback_query(F.data == "check_subscription")
async def check_subscription_callback(
    callback: CallbackQuery,
):
    if callback.from_user.id in ADMINS:
        await callback.message.delete()

        await callback.message.answer(
            "✅ Admin aniqlandi.",
            reply_markup=main_menu(True),
        )

        await callback.answer()

        return

    subscribed = await check_subscription(
        callback.bot,
        callback.from_user,
    )

    if not subscribed:
        await send_subscription_message(callback)

        await callback.answer(
            "❌ Avval barcha kanallarga obuna bo'ling.",
            show_alert=True,
        )

        return

    lang = await get_language(callback.from_user.id)

    await callback.message.delete()

    await callback.message.answer(
        get_text(lang, "welcome").format(
            name=callback.from_user.full_name,
        ),
        reply_markup=main_menu(False),
    )

    await callback.answer(
        "✅ Obuna muvaffaqiyatli tekshirildi."
    )


async def require_subscription(message) -> bool:
    if message.from_user.id in ADMINS:
        return False

    subscribed = await check_subscription(
        message.bot,
        message.from_user,
    )

    if subscribed:
        return False

    lang = await get_language(message.from_user.id)

    await message.answer(
        get_text(lang, "force_subscribe"),
        reply_markup=await required_subscription_keyboard(),
    )

    return True
