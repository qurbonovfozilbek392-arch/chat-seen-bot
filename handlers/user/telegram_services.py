from aiogram import Router, F
from aiogram.types import Message

from keyboards.reply.telegram_services_menu import telegram_services_menu
from keyboards.reply.smm_menu import smm_menu

router = Router()


@router.message(F.text == "⭐ Telegram xizmatlari")
async def telegram_services(message: Message):
    await message.answer(
        "⭐ <b>Telegram xizmatlari</b>\n\n"
        "Kerakli xizmatni tanlang.",
        reply_markup=telegram_services_menu(),
    )


@router.message(F.text == "⬅️ Xizmatlar")
async def back_services(message: Message):
    await message.answer(
        "📦 <b>Xizmatlar</b>\n\n"
        "Platformani tanlang.",
        reply_markup=smm_menu(),
    )


@router.message(F.text == "⭐ Telegram Stars")
async def telegram_stars(message: Message):
    await message.answer(
        "⭐ Telegram Stars\n\n"
        "🚧 Tez orada ishga tushadi."
    )


@router.message(F.text == "👑 Telegram Premium")
async def telegram_premium(message: Message):
    await message.answer(
        "👑 Telegram Premium\n\n"
        "🚧 Tez orada ishga tushadi."
    )


@router.message(F.text == "🎁 Telegram Gifts")
async def telegram_gifts(message: Message):
    await message.answer(
        "🎁 Telegram Gifts\n\n"
        "🚧 Tez orada ishga tushadi."
    )


@router.message(F.text == "📱 Telegram raqamlari")
async def telegram_numbers(message: Message):
    await message.answer(
        "📱 Telegram raqamlari\n\n"
        "🚧 Tez orada ishga tushadi."
    )
