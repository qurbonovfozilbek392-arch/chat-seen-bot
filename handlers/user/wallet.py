from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.wallet import CreatePinState

router = Router()

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User


@router.message(F.text == "👛 Wallet")
async def wallet_menu(message: Message):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(User.telegram_id == message.from_user.id)
        )
        user = result.scalar_one()

    pin = "✅ O'rnatilgan" if user.pin_hash else "❌ O'rnatilmagan"

    text = (
        "👛 <b>Wallet</b>\n\n"
        f"💰 Balans: <b>{user.balance:,}</b> so'm\n"
        f"🆔 Wallet ID: <code>{user.wallet_id}</code>\n"
        f"🔐 Holati: 🟢 Faol\n"
        f"🔑 PIN: {pin}"
    )

    await message.answer(
        text,
        reply_markup=ReplyKeyboardRemove()
    )

@router.message(F.text == "🔐 PIN yaratish")
async def create_pin(message: Message, state: FSMContext):
    await state.set_state(CreatePinState.create_pin)

    await message.answer(
        "🔐 <b>Wallet PIN yaratish</b>\n\n"
        "6 xonali PIN kod kiriting."
    )

from aiogram.types import ReplyKeyboardRemove


@router.message(CreatePinState.create_pin)
async def create_pin_step(message: Message, state: FSMContext):
    pin = message.text.strip()

    if not pin.isdigit() or len(pin) != 6:
        await message.answer(
            "❌ PIN faqat 6 ta raqamdan iborat bo'lishi kerak.\n\n"
            "Qaytadan kiriting:"
        )
        return

    await state.update_data(pin=pin)
    await state.set_state(CreatePinState.confirm_pin)

    await message.answer(
        "🔁 PIN kodni yana bir marta kiriting."
    )

from sqlalchemy import update

from database.database import SessionLocal
from database.models.user import User
from utils.security import hash_pin


@router.message(CreatePinState.confirm_pin)
async def confirm_pin(message: Message, state: FSMContext):
    data = await state.get_data()

    if message.text != data["pin"]:
        await state.clear()

        await message.answer(
            "❌ PIN kodlar mos kelmadi.\n\n"
            "Qaytadan boshlang."
        )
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
        "✅ Wallet PIN muvaffaqiyatli yaratildi."
    )
