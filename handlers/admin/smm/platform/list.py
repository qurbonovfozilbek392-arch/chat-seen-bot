from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from config import ADMINS

from services.platform_service import get_platforms

from keyboards.inline.platform_admin import (
    platform_list_keyboard,
)

router = Router()


@router.message(F.text == "📋 Platformalar")
async def platform_list(message: Message):
    if message.from_user.id not in ADMINS:
        return

    platforms = await get_platforms()

    if not platforms:
        await message.answer(
            "📭 Hozircha platformalar mavjud emas."
        )
        return

    await message.answer(
        "📋 <b>Platformalar</b>\n\n"
        "Kerakli platformani tanlang.",
        reply_markup=platform_list_keyboard(
            platforms,
        ),
    )

@router.callback_query(F.data == "platform_list")
async def callback_platform_list(callback: CallbackQuery):
    platforms = await get_platforms()

    if not platforms:
        await callback.answer(
            "Platformalar topilmadi.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        "📋 <b>Platformalar</b>\n\n"
        "Kerakli platformani tanlang.",
        reply_markup=platform_list_keyboard(
            platforms,
        ),
    )

    await callback.answer()
