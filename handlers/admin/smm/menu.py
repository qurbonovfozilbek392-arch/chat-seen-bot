from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS

from keyboards.reply.smm_admin_menu import smm_admin_menu
from keyboards.reply.admin_menu import admin_menu

router = Router()


@router.message(F.text == "📦 SMM boshqaruvi")
async def smm_menu_handler(message: Message):
    if message.from_user.id not in ADMINS:
        await message.answer(
            "❌ Siz admin emassiz."
        )
        return

    await message.answer(
        "📦 <b>SMM boshqaruvi</b>\n\n"
        "Bu bo'lim orqali:\n\n"
        "• Platformalar\n"
        "• Bo'limlar\n"
        "• Xizmatlar\n"
        "• API lar\n\n"
        "boshqariladi.\n\n"
        "━━━━━━━━━━━━━━\n"
        "⚡ Chat Seen Bot\n"
        "© Fozilbek Qurbonov",
        reply_markup=smm_admin_menu(),
    )


@router.message(F.text == "⬅️ Admin panel")
async def back_admin_panel(message: Message):
    if message.from_user.id not in ADMINS:
        return

    await message.answer(
        "🛠 <b>Admin panel</b>",
        reply_markup=admin_menu(),
    )
