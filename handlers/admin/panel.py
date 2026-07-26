from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS
from keyboards.reply.admin_menu import admin_menu


router = Router()


@router.message(F.text == "🛠 Admin panel")
async def admin_panel(message: Message):

    if message.from_user.id not in ADMINS:
        await message.answer(
            "❌ Siz admin emassiz."
        )
        return

    text = (
        "🛠 <b>CHAT SEEN BOT ⚡️</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "👨‍💼 <b>Admin boshqaruv paneli</b>\n\n"

        "Xush kelibsiz!\n\n"

        "Bu yerda botning barcha asosiy\n"
        "sozlamalari, foydalanuvchilar,\n"
        "wallet va buyurtmalarni\n"
        "boshqarishingiz mumkin.\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "⚙️ Kerakli bo'limni quyidagi\n"
        "menyudan tanlang.\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "💙 <b>CHAT SEEN BOT ⚡️</b>\n"
        "Professional SMM boshqaruv platformasi"
    )

    await message.answer(
        text,
        reply_markup=admin_menu(),
    )
