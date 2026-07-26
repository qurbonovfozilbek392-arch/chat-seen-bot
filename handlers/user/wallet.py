from datetime import timedelta

from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from sqlalchemy import select, update, or_, desc

from database.database import SessionLocal
from database.models.user import User
from database.models.transaction import Transaction

from keyboards.reply.wallet import wallet_menu
from keyboards.reply.main_menu import main_menu

from states.wallet import (
    CreatePinState,
    ChangePinState,
)

from utils.security import hash_pin
from services.pin_service import check_pin

router = Router()

@router.message(F.text == "👛 Wallet")
async def wallet_handler(message: Message):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )
        user = result.scalar_one_or_none()

    if user is None:
        await message.answer("❌ Foydalanuvchi topilmadi.")
        return

    pin_status = (
        "✅ O'rnatilgan"
        if user.pin_hash
        else "❌ O'rnatilmagan"
    )

    wallet_id = user.wallet_id or "❌ Mavjud emas"

    full_name = (
        user.full_name.strip()
        if user.full_name
        else message.from_user.full_name
    )

    status = (
        "🟢 Faol"
        if user.wallet_status == "active"
        else "🔴 Bloklangan"
    )

    text = (
        "👛 <b>CHAT SEEN BOT ⚡️</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "💳 <b>Wallet markazi</b>\n\n"

        f"Xush kelibsiz, <b>{full_name}</b>!\n\n"

        "Wallet orqali balansingizni xavfsiz\n"
        "boshqaring, mablag' o'tkazing va\n"
        "tranzaksiyalaringizni nazorat qiling.\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "🆔 <b>Wallet ID</b>\n"
        f"<code>{wallet_id}</code>\n\n"

        "💰 <b>Mavjud balans</b>\n"
        f"<b>{user.balance:,} so'm</b>\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "🔐 <b>PIN himoyasi</b>\n"
        f"{pin_status}\n\n"

        "🛡 <b>Xavfsizlik holati</b>\n"
        "🟢 Himoyalangan\n\n"

        "💼 <b>Wallet holati</b>\n"
        f"{status}\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "💙 <b>CHAT SEEN BOT ⚡️</b>\n"
        "Professional SMM boshqaruv platformasi\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "👨‍💻 <b>Asoschi va loyiha rahbari</b>\n"
        "<b>Fozilbek Qurbonov</b>"
    )

    await message.answer(
        text,
        reply_markup=wallet_menu(),
    )


@router.message(F.text == "⬅️ Orqaga")
async def back_menu(message: Message):
    await message.answer(
        "🏠 Bosh menyu",
        reply_markup=main_menu(),
    )

@router.message(F.text == "🔐 PIN yaratish")
async def create_pin(message: Message, state: FSMContext):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )
        user = result.scalar_one_or_none()

    if user is None:
        await message.answer("❌ Foydalanuvchi topilmadi.")
        return

    if user.pin_hash:
        await message.answer(
            "❌ Wallet PIN allaqachon yaratilgan.\n\n"
            "Uni o'zgartirish uchun 🔄 PIN o'zgartirish bo'limidan foydalaning."
        )
        return

    await state.set_state(CreatePinState.create_pin)

    await message.answer(
        "🔐 Wallet PIN yaratish\n\n"
        "6 xonali PIN kod kiriting."
    )


@router.message(CreatePinState.create_pin)
async def create_pin_step(message: Message, state: FSMContext):
    pin = message.text.strip()

    if not pin.isdigit() or len(pin) != 6:
        await message.answer(
            "❌ PIN 6 ta raqamdan iborat bo'lishi kerak.\n"
            "Qaytadan kiriting."
        )
        return

    await state.update_data(pin=pin)
    await state.set_state(CreatePinState.confirm_pin)

    await message.answer(
        "🔁 PIN kodni yana bir marta kiriting."
    )

@router.message(CreatePinState.confirm_pin)
async def confirm_pin(message: Message, state: FSMContext):
    data = await state.get_data()

    if message.text.strip() != data["pin"]:
        await state.clear()
        await message.answer("❌ PIN kodlar mos kelmadi.")
        return

    async with SessionLocal() as session:
        await session.execute(
            update(User)
            .where(User.telegram_id == message.from_user.id)
            .values(
                pin_hash=hash_pin(data["pin"])
            )
        )

        await session.commit()

    await state.clear()

    await message.answer(
        "✅ Wallet PIN muvaffaqiyatli yaratildi.",
        reply_markup=wallet_menu(),
    )

@router.message(F.text == "🔄 PIN o'zgartirish")
async def change_pin_start(message: Message, state: FSMContext):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )
        user = result.scalar_one_or_none()

    if user is None:
        await message.answer("❌ Foydalanuvchi topilmadi.")
        return

    if not user.pin_hash:
        await message.answer(
            "❌ Siz hali Wallet PIN yaratmagansiz."
        )
        return

    await state.set_state(ChangePinState.old_pin)

    await message.answer(
        "🔐 Eski PIN kodingizni kiriting."
    )


@router.message(ChangePinState.old_pin)
async def change_pin_old(message: Message, state: FSMContext):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )
        user = result.scalar_one_or_none()

        success, text = check_pin(
            user,
            message.text.strip(),
        )

        await session.merge(user)
        await session.commit()

    if not success:
        await message.answer(text)
        return

    await state.set_state(ChangePinState.new_pin)

    await message.answer(
        "🔐 Yangi 6 xonali PIN kodni kiriting."
    )

@router.message(ChangePinState.new_pin)
async def change_pin_new(message: Message, state: FSMContext):
    pin = message.text.strip()

    if not pin.isdigit() or len(pin) != 6:
        await message.answer(
            "❌ PIN 6 ta raqamdan iborat bo'lishi kerak."
        )
        return

    await state.update_data(new_pin=pin)
    await state.set_state(ChangePinState.confirm_new_pin)

    await message.answer(
        "🔁 Yangi PIN kodni yana bir marta kiriting."
    )


@router.message(ChangePinState.confirm_new_pin)
async def change_pin_confirm(message: Message, state: FSMContext):
    data = await state.get_data()

    if message.text.strip() != data["new_pin"]:
        await state.clear()
        await message.answer("❌ PIN kodlar mos kelmadi.")
        return

    async with SessionLocal() as session:
        await session.execute(
            update(User)
            .where(User.telegram_id == message.from_user.id)
            .values(
                pin_hash=hash_pin(data["new_pin"])
            )
        )

        await session.commit()

    await state.clear()

    await message.answer(
        "✅ Wallet PIN muvaffaqiyatli o'zgartirildi.",
        reply_markup=wallet_menu(),
    )

@router.message(F.text == "📜 Tarix")
async def transaction_history(message: Message):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )
        user = result.scalar_one_or_none()

        if user is None:
            await message.answer("❌ Foydalanuvchi topilmadi.")
            return

        result = await session.execute(
            select(Transaction)
            .where(
                or_(
                    Transaction.sender_id == user.id,
                    Transaction.receiver_id == user.id,
                )
            )
            .order_by(desc(Transaction.created_at))
            .limit(10)
        )

        transactions = result.scalars().all()

        if not transactions:
            await message.answer("📭 Tranzaksiyalar mavjud emas.")
            return

        text = "📜 <b>Oxirgi 10 ta tranzaksiya</b>\n\n"

        for trx in transactions:

            if trx.type == "transfer":
                if trx.sender_id == user.id:
                    icon = "📤"
                    title = "Transfer yuborildi"
                else:
                    icon = "📥"
                    title = "Transfer qabul qilindi"

            elif trx.type == "admin_add":
                icon = "➕"
                title = "Admin balans qo'shdi"

            elif trx.type == "admin_remove":
                icon = "➖"
                title = "Admin balans ayirdi"

            elif trx.type == "admin_set":
                icon = "♻️"
                title = "Admin balansni o'rnatdi"

            elif trx.type == "topup":
                icon = "💳"
                title = "Hisob to'ldirildi"

            elif trx.type == "order":
                icon = "🛒"
                title = "Buyurtma to'lovi"

            elif trx.type == "order_refund":
                icon = "↩️"
                title = "Pul qaytarildi"

            else:
                icon = "📄"
                title = trx.type

            text += (
                f"{icon} <b>{title}</b>\n"
                f"💰 {trx.amount:,} so'm\n"
                f"🆔 <code>{trx.transaction_id}</code>\n"
                f"📅 {(trx.created_at + timedelta(hours=5)).strftime('%d.%m.%Y %H:%M')}\n\n"
            )

        await message.answer(text)
