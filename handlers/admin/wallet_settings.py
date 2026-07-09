from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS
from keyboards.reply.wallet_settings_menu import (
    wallet_settings_menu,
)

router = Router()


@router.message(F.text == "💼 Wallet sozlamalari")
async def wallet_settings(message: Message):
    if message.from_user.id not in ADMINS:
        await message.answer(
            "❌ Siz admin emassiz."
        )
        return

    await message.answer(
        "💼 <b>Wallet sozlamalari</b>\n\n"
        "Kerakli bo'limni tanlang.",
        reply_markup=wallet_settings_menu(),
    )
