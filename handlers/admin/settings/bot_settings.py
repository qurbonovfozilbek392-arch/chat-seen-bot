from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS

from services.settings_service import set_setting

from keyboards.reply.bot_settings import bot_settings_menu
from keyboards.reply.settings_menu import settings_menu

router = Router()


@router.message(F.text == "🤖 Bot sozlamalari")
async def bot_settings(message: Message):
    if message.from_user.id not in ADMINS:
        return

    await message.answer(
        "🤖 <b>Bot sozlamalari</b>\n\n"
        "Quyidagi bo'limlardan birini tanlang.",
        reply_markup=bot_settings_menu(),
    )

@router.message(F.text == "📝 Texnik ish matni")
async def maintenance_text(message: Message):
    if message.from_user.id not in ADMINS:
        return

    await message.answer(
        "🚧 Bu bo'lim hali ishlab chiqilmoqda."
    )

@router.message(F.text == "🟢 Texnik ishni yoqish")
async def maintenance_enable(message: Message):
    if message.from_user.id not in ADMINS:
        return

    await set_setting(
        "maintenance_mode",
        "true",
    )

    await message.answer(
        "✅ Texnik ish rejimi yoqildi."
    )


@router.message(F.text == "🔴 Texnik ishni o'chirish")
async def maintenance_disable(message: Message):
    if message.from_user.id not in ADMINS:
        return

    await set_setting(
        "maintenance_mode",
        "false",
    )

    await message.answer(
        "✅ Bot yana foydalanuvchilar uchun ochildi."
    )


@router.message(F.text == "⬅️ Sozlamalar")
async def back_settings(message: Message):
    if message.from_user.id not in ADMINS:
        return

    await message.answer(
        "⚙️ <b>Sozlamalar</b>",
        reply_markup=settings_menu(),
    )
