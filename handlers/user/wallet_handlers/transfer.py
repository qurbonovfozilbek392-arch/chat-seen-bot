from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User

from states.wallet import TransferState

from services.pin_service import check_pin
from services.transaction_service import transfer_balance

router = Router()


@router.message(F.text == "💸 Pul yuborish")
async def transfer_start(
    message: Message,
    state: FSMContext,
):
    await state.clear()

    await state.set_state(
        TransferState.wallet_id
    )

    await message.answer(
        "💸 <b>Pul yuborish</b>\n\n"
        "🆔 Qabul qiluvchining Wallet ID sini kiriting."
    )


@router.message(TransferState.wallet_id)
async def transfer_wallet(
    message: Message,
    state: FSMContext,
):
    wallet_id = message.text.strip().upper()

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.wallet_id == wallet_id
            )
        )

        receiver = result.scalar_one_or_none()

    if receiver is None:
        await message.answer(
            "❌ Wallet ID topilmadi.\n\n"
            "Qaytadan kiriting."
        )
        return

    if receiver.telegram_id == message.from_user.id:
        await message.answer(
            "❌ O'zingizga pul yubora olmaysiz."
        )
        return

    await state.update_data(
        receiver_id=receiver.id,
        receiver_wallet=receiver.wallet_id,
        receiver_name=receiver.full_name,
    )

    await state.set_state(
        TransferState.amount
    )

    await message.answer(
        f"👤 Qabul qiluvchi: <b>{receiver.full_name}</b>\n"
        f"🆔 Wallet: <code>{receiver.wallet_id}</code>\n\n"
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
            "❌ Summa faqat raqam bo'lishi kerak."
        )
        return

    amount = int(text)

    if amount < 1000:
        await message.answer(
            "❌ Minimal transfer summasi: <b>1 000 so'm</b>."
        )
        return

    if amount > 1_000_000:
        await message.answer(
            "❌ Maksimal transfer summasi: <b>1 000 000 so'm</b>."
        )
        return

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

        sender = result.scalar_one_or_none()

    if sender is None:
        await state.clear()

        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        return

    if sender.balance < amount:
        await message.answer(
            "❌ Hisobingizda mablag' yetarli emas.\n\n"
            f"💰 Balans: <b>{sender.balance:,} so'm</b>"
        )
        return

    await state.update_data(
        amount=amount
    )

    await state.set_state(
        TransferState.confirm
    )

    await message.answer(
        "📋 <b>Transferni tasdiqlang</b>\n\n"
        f"👤 Qabul qiluvchi: <b>{(await state.get_data())['receiver_name']}</b>\n"
        f"💰 Summa: <b>{amount:,} so'm</b>\n\n"
        "🔐 Endi Wallet PIN kodingizni kiriting."
    )

@router.message(TransferState.confirm)
async def transfer_confirm(
    message: Message,
    state: FSMContext,
):
    data = await state.get_data()

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

        sender = result.scalar_one_or_none()

    if sender is None:
        await state.clear()

        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        return

    if sender.pin_hash is None:
        await state.clear()

        await message.answer(
            "❌ Avval Wallet PIN yarating."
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
        await message.answer(
            f"❌ {result}"
        )
        return

    try:
        await message.bot.send_message(
            chat_id=result["receiver_telegram_id"],
            text=(
                "🎉 <b>Sizga pul kelib tushdi!</b>\n\n"
                f"💰 Summa: <b>{data['amount']:,} so'm</b>\n"
                f"💳 Yangi balans: <b>{result['receiver_balance']:,} so'm</b>\n"
                f"🧾 Tranzaksiya ID: "
                f"<code>{result['transaction_id']}</code>"
            ),
        )
    except Exception:
        pass

    await message.answer(
        "✅ <b>Pul muvaffaqiyatli yuborildi!</b>\n\n"
        f"👤 Qabul qiluvchi: <b>{data['receiver_name']}</b>\n"
        f"🆔 Wallet: <code>{data['receiver_wallet']}</code>\n"
        f"💰 Summa: <b>{data['amount']:,} so'm</b>\n"
        f"🧾 Tranzaksiya ID: "
        f"<code>{result['transaction_id']}</code>"
    )


