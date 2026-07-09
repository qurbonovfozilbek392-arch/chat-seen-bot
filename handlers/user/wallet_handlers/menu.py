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
        user = await session.scalar(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

    if user is None:
        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        return

    pin_status = (
        "✅ O'rnatilgan"
        if user.pin_hash
        else "❌ O'rnatilmagan"
    )

    wallet_id = user.wallet_id or "❌ Mavjud emas"

    status = (
        "🟢 Faol"
        if user.wallet_status == "active"
        else "🔴 Bloklangan"
    )

    text = (
        "👛 <b>Wallet</b>\n\n"
        f"🆔 Wallet ID: <code>{wallet_id}</code>\n"
        f"💰 Balans: <b>{user.balance:,}</b> so'm\n"
        f"🔐 PIN: {pin_status}\n"
        f"📌 Holati: {status}"
    )

    await message.answer(
        text,
        reply_markup=wallet_menu(),
    )
