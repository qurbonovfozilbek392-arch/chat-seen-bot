from aiogram import Router, F
from aiogram.types import Message

from keyboards.reply.main_menu import main_menu
from services.language_service import set_language

from services.referral_complete_service import complete_referral
from services.transaction_service import referral_reward

from services.referral_bonus_service import get_referral_bonus

router = Router()


@router.message(F.text == "🇺🇿 O'zbekcha")
async def uz_handler(message: Message):
    first_registration = await set_language(
        message.from_user.id,
        "uz",
    )

    bonus = await get_referral_bonus()

    success, result = await referral_reward(
        referrer_id=referral.referrer_id,
        amount=bonus,
    )

    if success:
        await message.bot.send_message(
            result["telegram_id"],
            (
                "🎉 <b>Referal bonusi berildi!</b>\n\n"
                "Siz taklif qilgan foydalanuvchi ro'yxatdan muvaffaqiyatli o'tdi.\n\n"
                f"💰 Bonus: <b>{bonus:,} so'm</b>\n"
                f"💳 Joriy balans: <b>{result['balance']:,} so'm</b>\n\n"
                "Tabriklaymiz va faol ishtirokingiz uchun rahmat! 🚀"
            ),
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

    bonus = await get_referral_bonus()

    success, result = await referral_reward(
        referrer_id=referral.referrer_id,
        amount=bonus,
    )

    if success:
        await message.bot.send_message(
            result["telegram_id"],
            (
                "🎉 <b>Referal bonusi berildi!</b>\n\n"
                "Siz taklif qilgan foydalanuvchi ro'yxatdan muvaffaqiyatli o'tdi.\n\n"
                f"💰 Bonus: <b>{bonus:,} so'm</b>\n"
                f"💳 Joriy balans: <b>{result['balance']:,} so'm</b>\n\n"
                "Tabriklaymiz va faol ishtirokingiz uchun rahmat! 🚀"
            ),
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

    bonus = await get_referral_bonus()

    success, result = await referral_reward(
        referrer_id=referral.referrer_id,
        amount=bonus,
    )

    if success:
        await message.bot.send_message(
            result["telegram_id"],
            (
                "🎉 <b>Referal bonusi berildi!</b>\n\n"
                "Siz taklif qilgan foydalanuvchi ro'yxatdan muvaffaqiyatli o'tdi.\n\n"
                f"💰 Bonus: <b>{bonus:,} so'm</b>\n"
                f"💳 Joriy balans: <b>{result['balance']:,} so'm</b>\n\n"
                "Tabriklaymiz va faol ishtirokingiz uchun rahmat! 🚀"
            ),
        )

    await message.answer(
        "✅ Язык изменён на русский.",
        reply_markup=main_menu(False),
    )
