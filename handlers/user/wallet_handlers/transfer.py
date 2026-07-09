from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User

from states.wallet import TransferState

from services.pin_service import check_pin
from services.transaction_service import (
    transfer_balance,
)

from services.settings_service import get_bool
from services.settings_service import get_bool, get_int

from services.settings_service import get_bool, get_int, get_setting

router = Router()

@router.message(F.text == "💸 Pul yuborish")
async def transfer_start(
    message: Message,
    state: FSMContext,
):
    transfer_enabled = await get_bool("transfer_enabled")

    if not transfer_enabled:
        await message.answer(
            "❌ Transfer xizmati vaqtincha o'chirilgan."
        )
        return

    await state.clear()

    async with SessionLocal() as session:
        sender = await session.scalar(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

    if sender is None:
        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        return

    if sender.wallet_status != "active":
        await message.answer(
            "❌ Wallet faol emas."
        )
        return

    if sender.pin_hash is None:
        await message.answer(
            "❌ Avval Wallet PIN yarating."
        )
        return

    await state.set_state(
        TransferState.wallet_id
    )

    await message.answer(
        "💸 <b>Pul yuborish</b>\n\n"
        "🆔 Qabul qiluvchining Wallet ID sini kiriting."
    )

@router.message(TransferState.wallet_id)
async def transfer_wallet_id(
    message: Message,
    state: FSMContext,
):
    wallet_id = message.text.strip().upper()

    async with SessionLocal() as session:
        receiver = await session.scalar(
            select(User).where(
                User.wallet_id == wallet_id
            )
        )

    if receiver is None:
        await message.answer(
            "❌ Wallet topilmadi.\n\n"
            "Wallet ID ni qaytadan kiriting."
        )
        return

    if receiver.telegram_id == message.from_user.id:
        await message.answer(
            "❌ O'zingizga pul yubora olmaysiz."
        )
        return

    if receiver.wallet_status != "active":
        await message.answer(
            "❌ Ushbu Wallet faol emas."
        )
        return

    await state.update_data(
        receiver_wallet=receiver.wallet_id,
        receiver_name=receiver.full_name,
        receiver_id=receiver.id,
    )

    await state.set_state(
        TransferState.amount
    )

    await message.answer(
        f"👤 Qabul qiluvchi: <b>{receiver.full_name}</b>\n"
        f"🆔 <code>{receiver.wallet_id}</code>\n\n"
        "💰 Yuboriladigan summani kiriting."
    )

@router.message(TransferState.amount)
async def transfer_amount(
    message: Message,
    state: FSMContext,
):
    text = message.text.replace(" ", "").strip()

    if not text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(text)

    min_transfer = await get_int("min_transfer")

    if amount < min_transfer:
        await message.answer(
            f"❌ Minimal transfer summasi {min_transfer:,} so'm."
        )
        return

    async with SessionLocal() as session:
        sender = await session.scalar(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

    if sender is None:
        await state.clear()

        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        return

    if sender.wallet_status != "active":
        await state.clear()

        await message.answer(
            "❌ Wallet faol emas."
        )
        return

    if sender.balance < amount:
        await message.answer(
            "❌ Hisobingizda mablag' yetarli emas.\n\n"
            f"💰 Balans: <b>{sender.balance:,} so'm</b>"
        )
        return

    await state.update_data(
        amount=amount,
    )

    data = await state.get_data()

    await state.set_state(
        TransferState.confirm
    )

    await message.answer(
        "📋 <b>Transferni tasdiqlang</b>\n\n"
        f"👤 Qabul qiluvchi: <b>{data['receiver_name']}</b>\n"
        f"🆔 <code>{data['receiver_wallet']}</code>\n"
        f"💰 Summa: <b>{amount:,} so'm</b>\n\n"
        "🔐 Wallet PIN kodni kiriting."
    )

@router.message(TransferState.confirm)
async def transfer_confirm(
    message: Message,
    state: FSMContext,
):
    data = await state.get_data()

    async with SessionLocal() as session:
        sender = await session.scalar(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

    if sender is None:
        await state.clear()
        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        return

    success, text = check_pin(
        sender,
        message.text.strip(),
    )

    async with SessionLocal() as session:
        await session.merge(sender)
        await session.commit()

    if not success:
        await message.answer(text)
        return

    success, result = await transfer_balance(
        sender_telegram_id=message.from_user.id,
        receiver_wallet_id=data["receiver_wallet"],
        amount=data["amount"],
    )

    await state.clear()

    if not success:
        await message.answer(f"❌ {result}")
        return

    try:
        await message.bot.send_message(
            result["receiver_telegram_id"],
            "🎉 <b>Sizga pul kelib tushdi!</b>\n\n"
            f"💰 Summa: <b>{data['amount']:,} so'm</b>\n"
            f"💳 Balans: <b>{result['receiver_balance']:,} so'm</b>\n"
            f"🧾 Tranzaksiya: <code>{result['transaction_id']}</code>",
        )
    except Exception:
        pass

    await message.answer(
        "✅ <b>Transfer muvaffaqiyatli bajarildi.</b>\n\n"
        f"👤 Qabul qiluvchi: <b>{data['receiver_name']}</b>\n"
        f"🆔 <code>{data['receiver_wallet']}</code>\n"
        f"💰 Summa: <b>{data['amount']:,} so'm</b>\n"
        f"💳 Qolgan balans: <b>{result['sender_balance']:,} so'm</b>\n"
        f"🧾 Tranzaksiya: <code>{result['transaction_id']}</code>",
    )
