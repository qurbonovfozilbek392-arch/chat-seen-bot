from aiogram import Router, F
from aiogram.types import Message
from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User
from keyboards.inline.profile import profile_keyboard

router = Router()


@router.message(F.text == "👤 Mening hisobim")
async def profile_handler(message: Message):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == message.from_user.id)
        )
        user = result.scalar_one_or_none()

    if not user:
        await message.answer("❌ Foydalanuvchi topilmadi.")
        return

    premium = "✅ Faol" if user.is_premium else "❌ Faol emas"

    username = (
        f"@{user.username}"
        if user.username
        else "❌ Mavjud emas"
    )

    pin = "✅ O'rnatilgan" if user.pin_hash else "❌ O'rnatilmagan"

    wallet = user.wallet_id if user.wallet_id else "❌ Mavjud emas"

    birthday = (
        user.birth_date.strftime("%d.%m.%Y")
        if user.birth_date
        else "❌ Kiritilmagan"
    )

    text = (
        "👤 <b>Mening hisobim</b>\n\n"
        f"🆔 Telegram ID: <code>{user.telegram_id}</code>\n"
        f"💳 Wallet ID: <code>{wallet}</code>\n\n"
        f"👤 Ism: {user.full_name}\n"
        f"📛 Username: {username}\n\n"
        f"💰 Balans: <b>{user.balance:,}</b> so'm\n"
        f"👑 Premium: {premium}\n"
        f"🔐 PIN: {pin}\n"
        f"🎂 Tug'ilgan sana: {birthday}\n\n"
        f"📅 Ro'yxatdan o'tgan:\n"
        f"{user.created_at.strftime('%d.%m.%Y %H:%M')}"
    )

    await message.answer(
        text,
        reply_markup=profile_keyboard(
            has_birth_date=user.birth_date is not None
        )
    )
