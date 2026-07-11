from aiogram import Router, F
from aiogram.types import Message

from keyboards.reply.main_menu import main_menu
from services.language_service import set_language

router = Router()


@router.message(F.text == "🇺🇿 O'zbekcha")
async def uz_handler(message: Message):
    first_registration = await set_language(
        message.from_user.id,
        "uz",
    )

    await message.answer(
        "✅ Til O'zbek tiliga o'zgartirildi.",
        reply_markup=main_menu(False),
    )


@router.message(F.text == "🇬🇧 English")
async def en_handler(message: Message):
    first_registration = await set_language(
        message.from_user.id,
        "en",
    )

    await message.answer(
        "✅ Language changed to English.",
        reply_markup=main_menu(False),
    )


@router.message(F.text == "🇷🇺 Русский")
async def ru_handler(message: Message):
    first_registration = await set_language(
        message.from_user.id,
        "ru",
    )

    await message.answer(
        "✅ Язык изменён на русский.",
        reply_markup=main_menu(False),
    )
