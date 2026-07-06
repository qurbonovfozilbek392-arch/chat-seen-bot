from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from sqlalchemy import select

from config import ADMINS

from database.database import SessionLocal
from database.models.user import User

from keyboards.reply.wallet_admin_menu import (
    wallet_admin_menu,
    wallet_actions_menu,
)

from states.admin import WalletAdminState

from services.transaction_service import (
    admin_add_balance,
    admin_remove_balance,
)

router = Router()


@router.message(F.text == "💼 Wallet")
async def wallet_panel(message: Message, state: FSMContext):
    if message.from_user.id not in ADMINS:
        return

    await state.clear()

    await message.answer(
        "👛 <b>Wallet boshqaruvi</b>\n\n"
        "Kerakli bo'limni tanlang.",
        reply_markup=wallet_admin_menu(),
    )


@router.message(F.text == "🔍 Wallet qidirish")
async def search_wallet_start(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    await state.set_state(
        WalletAdminState.search_wallet
    )

    await message.answer(
        "🆔 Wallet ID ni kiriting.\n\n"
        "Masalan:\n"
        "<code>CS8HDEPEB2</code>"
    )


@router.message(WalletAdminState.search_wallet)
async def search_wallet(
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

        user = result.scalar_one_or_none()

    if user is None:
        await message.answer(
            "❌ Wallet topilmadi."
        )
        return

    await state.update_data(
        user_id=user.id,
        wallet_id=user.wallet_id,
    )

    await message.answer(
        f"👤 <b>{user.full_name}</b>\n\n"
        f"🆔 <code>{user.wallet_id}</code>\n"
        f"💰 Balans: <b>{user.balance:,} so'm</b>",
        reply_markup=wallet_actions_menu(),
    )

@router.message(F.text == "➕ Balans qo'shish")
async def add_balance_start(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    await state.set_state(
        WalletAdminState.add_amount
    )

    await message.answer(
        "💰 Qo'shiladigan summani kiriting."
    )


@router.message(WalletAdminState.add_amount)
async def add_balance_amount(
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

    if amount <= 0:
        await message.answer(
            "❌ Summa 0 dan katta bo'lishi kerak."
        )
        return

    data = await state.get_data()

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.id == data["user_id"]
            )
        )

        user = result.scalar_one()

    await state.update_data(
        amount=amount
    )

    await state.set_state(
        WalletAdminState.confirm_add
    )

    await message.answer(
        "✅ Tasdiqlaysizmi?\n\n"
        f"👤 {user.full_name}\n"
        f"🆔 {user.wallet_id}\n\n"
        f"Eski balans: {user.balance:,} so'm\n"
        f"Qo'shiladi: +{amount:,} so'm\n"
        f"Yangi balans: {user.balance + amount:,} so'm\n\n"
        "Tasdiqlash uchun <b>HA</b> deb yozing."
    )

@router.message(WalletAdminState.confirm_add)
async def confirm_add_balance(
    message: Message,
    state: FSMContext,
):
    if message.text.strip().lower() != "ha":
        await state.clear()

        await message.answer(
            "❌ Amal bekor qilindi.",
            reply_markup=wallet_admin_menu(),
        )
        return

    data = await state.get_data()

success, result = await admin_add_balance(
    data["wallet_id"],
    data["amount"],
)

if not success:
    await state.clear()

    await message.answer(
        f"❌ {result}",
        reply_markup=wallet_admin_menu(),
    )
    return

old_balance = result["balance"] - data["amount"]

    await state.clear()

    try:
await message.bot.send_message(
    result["telegram_id"],
    (
        "💰 Hisobingiz to'ldirildi.\n\n"
        f"➕ {data['amount']:,} so'm\n"
        f"💳 Balans: {result['balance']:,} so'm"
    ),
)

    except Exception:
        pass

    await message.answer(
        "✅ Balans muvaffaqiyatli to'ldirildi.\n\n"
        f"👤 {user.full_name}\n"
        f"🆔 {user.wallet_id}\n\n"
        f"Eski balans: {old_balance:,} so'm\n"
        f"Yangi balans: {user.balance:,} so'm",
        reply_markup=wallet_admin_menu(),
    )


@router.message(F.text == "➖ Balans ayirish")
async def remove_balance_start(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    await state.set_state(
        WalletAdminState.remove_amount
    )

    await message.answer(
        "💸 Ayiriladigan summani kiriting."
    )


@router.message(WalletAdminState.remove_amount)
async def remove_balance_amount(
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

    if amount <= 0:
        await message.answer(
            "❌ Summa 0 dan katta bo'lishi kerak."
        )
        return

    data = await state.get_data()

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.id == data["user_id"]
            )
        )

        user = result.scalar_one()

    if user.balance < amount:
        await message.answer(
            "❌ Balans yetarli emas."
        )
        return

    await state.update_data(
        amount=amount
    )

    await state.set_state(
        WalletAdminState.confirm_remove
    )

    await message.answer(
        "✅ Tasdiqlaysizmi?\n\n"
        f"👤 {user.full_name}\n"
        f"🆔 {user.wallet_id}\n\n"
        f"Eski balans: {user.balance:,} so'm\n"
        f"Ayiriladi: -{amount:,} so'm\n"
        f"Yangi balans: {user.balance - amount:,} so'm\n\n"
        "Tasdiqlash uchun <b>HA</b> deb yozing."
    )


@router.message(WalletAdminState.confirm_remove)
async def confirm_remove_balance(
    message: Message,
    state: FSMContext,
):
    if message.text.strip().lower() != "ha":
        await state.clear()

        await message.answer(
            "❌ Amal bekor qilindi.",
            reply_markup=wallet_admin_menu(),
        )
        return

    data = await state.get_data()

    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.id == data["user_id"]
            )
        )

        user = result.scalar_one()

        old_balance = user.balance
        user.balance -= data["amount"]

        await session.commit()

    await state.clear()

    try:
        await message.bot.send_message(
            user.telegram_id,
            (
                "💸 Admin tomonidan balansingizdan mablag' ayirildi.\n\n"
                f"➖ {data['amount']:,} so'm\n"
                f"💳 Balans: {user.balance:,} so'm"
            ),
        )
    except Exception:
        pass

await message.answer(
    "✅ Balans muvaffaqiyatli to'ldirildi.\n\n"
    f"👤 {result['full_name']}\n"
    f"🆔 {data['wallet_id']}\n\n"
    f"Eski balans: {old_balance:,} so'm\n"
    f"Yangi balans: {result['balance']:,} so'm",
    reply_markup=wallet_admin_menu(),
)

