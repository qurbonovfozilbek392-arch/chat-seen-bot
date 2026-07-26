from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS

from services.platform_service import get_platforms

from keyboards.reply.main_menu import main_menu
from keyboards.inline.platforms import platforms_keyboard

router = Router()


@router.message(F.text == "📦 Xizmatlar")
async def services_handler(message: Message):
    platforms = await get_platforms()

    if not platforms:
        await message.answer(
            "❌ Hozircha platformalar mavjud emas."
        )
        return

    platforms = [
        platform
        for platform in platforms
        if platform.is_active
    ]

    if not platforms:
        await message.answer(
            "❌ Faol platformalar topilmadi."
        )
        return

    await message.answer(
        "📦 <b>Xizmatlar</b>\n\n"
        "Kerakli platformani tanlang.",
        reply_markup=platforms_keyboard(
            platforms,
        ),
    )


@router.message(F.text == "⬅️ Asosiy menyu")
async def back_main_menu(message: Message):
    await message.answer(
        "🏠 <b>Asosiy menyu</b>",
        reply_markup=main_menu(
            is_admin=message.from_user.id in [
                int(x)
                for x in ADMINS
            ]
        ),
    )
