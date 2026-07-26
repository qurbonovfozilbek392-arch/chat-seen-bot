from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from config import ADMINS

from services.api_service import get_apis

from keyboards.inline.api_admin import (
    api_list_keyboard,
)

router = Router()


@router.message(F.text == "📋 API lar")
async def api_list(
    message: Message,
):
    if message.from_user.id not in ADMINS:
        return

    apis = await get_apis()

    if not apis:
        await message.answer(
            "📭 Hozircha API lar mavjud emas."
        )
        return

    await message.answer(
        "🌐 <b>API lar</b>\n\n"
        "Kerakli API ni tanlang.",
        reply_markup=api_list_keyboard(
            apis,
        ),
    )

@router.callback_query(
    F.data == "api_list",
)
async def api_list_callback(
    callback: CallbackQuery,
):
    apis = await get_apis()

    if not apis:
        await callback.answer(
            "API lar mavjud emas.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        "🌐 <b>API lar</b>\n\n"
        "Kerakli API ni tanlang.",
        reply_markup=api_list_keyboard(
            apis,
        ),
    )

    await callback.answer()

@router.callback_query(F.data == "api_list")
async def api_list_callback(callback: CallbackQuery):
    if callback.from_user.id not in ADMINS:
        return

    apis = await get_apis()

    if not apis:
        await callback.answer(
            "📭 Hozircha API lar mavjud emas.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        "📋 <b>API lar</b>\n\nKerakli API ni tanlang.",
        reply_markup=api_list_keyboard(apis),
    )

    await callback.answer()
