from datetime import datetime

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User
from states.wallet import BirthdayState

router = Router()


@router.callback_query(F.data == "set_birth_date")
async def set_birth_date(callback: CallbackQuery, state: FSMContext):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == callback.from_user.id
            )
        )
        user = result.scalar_one()

    if user.birth_date is not None:
        await callback.answer(
            "Tug'ilgan sana allaqachon o'rnatilgan.",
            show_alert=True
        )
        return

    await state.set_state(BirthdayState.enter_birth_date)

    await callback.message.answer(
        "🎂 <b>Tug‘ilgan sanangizni kiriting</b>\n\n"
        "📅 Sana formati:\n"
        "<code>DD.MM.YYYY</code>\n\n"
        "📝 Misol:\n"
        "<code>27.07.2008</code>\n\n"
        "⚠️ Tug‘ilgan sanangizni diqqat bilan tekshirib kiriting.\n"
        "Uni keyinchalik o‘zgartirib bo‘lmaydi."
    )

    await callback.answer()


@router.message(BirthdayState.enter_birth_date)
async def process_birth_date(message: Message, state: FSMContext):
    try:
        birth_date = datetime.strptime(
            message.text.strip(),
            "%d.%m.%Y"
        )
    except ValueError:
        await message.answer(
            "❌ Sana noto'g'ri formatda.\n\n"
            "📅 To'g'ri format:\n"
            "<code>27.07.2008</code>"
        )
        return

    today = datetime.today()

    age = (
        today.year
        - birth_date.year
        - (
            (today.month, today.day)
            < (birth_date.month, birth_date.day)
        )
    )

    if age < 13:
        await message.answer(
            "🚫 Chat Seen Bot faqat <b>13 yosh va undan katta</b> foydalanuvchilar uchun."
        )
        return

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

        user = result.scalar_one()

        if user.birth_date is not None:
            await message.answer(
                "🔒 Tug'ilgan sana allaqachon o'rnatilgan."
            )
            await state.clear()
            return

        user.birth_date = birth_date

        await session.commit()

    await message.answer(
        "✅ <b>Tug'ilgan sanangiz muvaffaqiyatli saqlandi.</b>\n\n"
        "🎉 Birthday System Siz uchun faollashtirildi."
    )

    await state.clear()
