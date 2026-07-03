from aiogram import Router, F
from aiogram.types import Message

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User

from keyboards.reply.wallet import wallet_menu

router = Router()


@router.message(F.text == "👛 Wallet")
async def wallet_menu_handler(message: Message):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == message.from_user.id)
        )
        user = result.scalar_one_or_none()

    if not user:
        await message.answer("❌ Foydalanuvchi topilmadi.")
        return

    pin_status = (
        "✅ O'rnatilgan"
        if user.pin_hash
        else "❌ O'rnatilmagan"
    )

    wallet_id = user.wallet_id or "❌ Mavjud emas"

    text = (
        "👛 <b>Wallet</b>\n\n"
        f"💰 Balans: <b>{user.balance:,}</b> so'm\n"
        f"🆔 Wallet ID: <code>{wallet_id}</code>\n"
        "🟢 Holati: Faol\n"
        f"🔐 PIN: {pin_status}"
    )

    await message.answer(
        text,
        reply_markup=wallet_menu(),
    )

