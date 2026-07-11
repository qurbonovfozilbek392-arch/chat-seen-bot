from aiogram import Router, F
from aiogram.types import Message

from keyboards.reply.referral import (
    referral_menu,
    share_referral_keyboard,
)
from services.referral_stats_service import (
    get_referral_count,
    get_referral_bonus_total,
)
from services.user_service import get_user_by_telegram_id

from config import ADMINS
from keyboards.reply.main_menu import main_menu

router = Router()


@router.message(F.text == "👥 Referal tizimi")
async def referral_menu_handler(message: Message):
    user = await get_user_by_telegram_id(
        message.from_user.id
    )

    if user is None:
        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        return

    referral_count = await get_referral_count(
        message.from_user.id
    )

    total_bonus = await get_referral_bonus_total(
        user.id
    )

    text = (
        "👥 <b>Referal tizimi</b>\n\n"
        "🔗 <b>Sizning referal havolangiz:</b>\n"
        f"https://t.me/chatseenuzzbot?start=ref_{message.from_user.id}\n\n"
        f"👥 Taklif qilinganlar: <b>{referral_count}</b>\n"
        f"💰 Jami bonus: <b>{total_bonus:,} so'm</b>\n\n"
        "📢 Har bir to'liq ro'yxatdan o'tgan foydalanuvchi uchun bonus beriladi."
    )

    await message.answer(
        text,
        reply_markup=referral_menu(),
    )

from aiogram.types import FSInputFile
from keyboards.reply.main_menu import main_menu


@router.message(F.text == "📤 Havolani ulashish")
async def share_referral_handler(message: Message):
    referral_link = (
        f"https://t.me/chatseenuzzbot?start=ref_{message.from_user.id}"
    )

    await message.answer(
        "📤 <b>Do'stlaringizni taklif qiling!</b>\n\n"
        "Quyidagi tugmani bosib referal havolangizni ulashing yoki havolani nusxalab yuboring.\n\n"
        f"<code>{referral_link}</code>",
        reply_markup=share_referral_keyboard(
            message.from_user.id
        ),
    )

@router.message(F.text == "📜 Tarix")
async def referral_history_handler(message: Message):
    await message.answer(
        "📜 Referal tarixi hozircha ishlab chiqilmoqda.\n"
        "Yaqin yangilanishlarda qo'shiladi."
    )


@router.message(F.text == "🔙 Orqaga")
async def referral_back_handler(message: Message):
    await message.answer(
        "🏠 Asosiy menyu",
        reply_markup=main_menu(
            message.from_user.id in ADMINS
        ),
    )
