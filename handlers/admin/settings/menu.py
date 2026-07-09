from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS
from keyboards.reply.settings_menu import settings_menu

router = Router()


@router.message(F.text == "⚙️ Sozlamalar")
async def settings_panel(message: Message):
    if message.from_user.id not in ADMINS:
        await message.answer(
            "❌ Siz admin emassiz."
        )
        return

    await message.answer(
        "⚙️ <b>Sozlamalar</b>\n\n"
        "Kerakli bo'limni tanlang.",
        reply_markup=settings_menu(),
    )
