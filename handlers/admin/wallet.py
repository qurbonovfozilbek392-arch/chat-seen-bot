from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from sqlalchemy import select

from config import ADMINS

from database.database import SessionLocal
from database.models.user import User

from states.admin import WalletAdminState

from keyboards.reply.admin_menu import admin_menu
from keyboards.reply.wallet_admin_menu import (
    wallet_admin_menu,
    wallet_actions_menu,
    wallet_confirm_menu,
)

from services.transaction_service import (
    admin_add_balance,
    admin_remove_balance,
    admin_set_balance,
)

router = Router()


def is_admin(user_id: int) -> bool:
    return user_id in ADMINS

@router.message(F.text == "💼 Wallet boshqaruvi")
async def wallet_panel(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    await state.clear()

    await message.answer(
        "👛 <b>Wallet boshqaruvi</b>\n\n"
        "Kerakli bo'limni tanlang.",
        reply_markup=wallet_admin_menu(),
    )

@router.message(F.text == "⬅️ Wallet menyu")
async def back_wallet_menu(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    await state.clear()

    await message.answer(
        "👛 <b>Wallet boshqaruvi</b>\n\n"
        "Kerakli bo'limni tanlang.",
        reply_markup=wallet_admin_menu(),
    )


@router.message(F.text == "⬅️ Admin panel")
async def back_admin_panel(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    await state.clear()

    await message.answer(
        "🛠 Admin panel",
        reply_markup=admin_menu(),
    )

@router.message(F.text == "🔍 Wallet qidirish")
async def search_wallet_start(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    await state.clear()
    await state.set_state(WalletAdminState.search_wallet)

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
    if not is_admin(message.from_user.id):
        return

    wallet_id = message.text.strip().upper()

    async with SessionLocal() as session:
        user = await session.scalar(
            select(User).where(
                User.wallet_id == wallet_id
            )
        )

    if user is None:
        await message.answer(
            "❌ Wallet topilmadi."
        )
        return

    # Wallet ma'lumotini saqlab qolamiz
    await state.update_data(
        wallet_id=user.wallet_id,
        user_id=user.id,
    )

    # Qidirish holatini tugatamiz, lekin data saqlanadi
    await state.set_state(None)

    await message.answer(
        f"👤 <b>{user.full_name}</b>\n\n"
        f"🆔 <code>{user.wallet_id}</code>\n"
        f"💰 Balans: <b>{user.balance:,} so'm</b>\n"
        f"🟢 Holati: <b>{user.wallet_status}</b>",
        reply_markup=wallet_actions_menu(),
    )

@router.message(F.text == "➕ Balans qo'shish")
async def add_balance_start(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    data = await state.get_data()

    wallet_id = data.get("wallet_id")

    if not wallet_id:
        await message.answer(
            "❌ Avval Wallet qidiring.",
            reply_markup=wallet_admin_menu(),
        )
        return

    await state.set_state(
        WalletAdminState.add_amount
    )

    await message.answer(
        "💰 Qo'shiladigan summani kiriting.\n\n"
        "Minimal summa: <b>1 000 so'm</b>"
    )

@router.message(WalletAdminState.add_amount)
async def add_balance_amount(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    text = message.text.replace(" ", "").strip()

    if not text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(text)

    if amount < 1000:
        await message.answer(
            "❌ Minimal summa 1 000 so'm."
        )
        return

    data = await state.get_data()

    wallet_id = data.get("wallet_id")

    if not wallet_id:
        await state.clear()

        await message.answer(
            "❌ Sessiya tugagan.\n"
            "Walletni qaytadan qidiring.",
            reply_markup=wallet_admin_menu(),
        )
        return

    await state.update_data(
        amount=amount,
    )

    await state.set_state(
        WalletAdminState.confirm_add
    )

    await message.answer(
        f"💰 Qo'shiladigan summa: <b>{amount:,} so'm</b>\n\n"
        "Tasdiqlaysizmi?",
        reply_markup=wallet_confirm_menu(),
    )

@router.message(WalletAdminState.confirm_add)
async def confirm_add_balance(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    if message.text == "❌ Bekor qilish":
        await state.clear()

        await message.answer(
            "❌ Amal bekor qilindi.",
            reply_markup=wallet_admin_menu(),
        )
        return

    if message.text != "✅ Tasdiqlash":
        await message.answer(
            "❌ Tugmalardan foydalaning."
        )
        return

    data = await state.get_data()

    success, result = await admin_add_balance(
        wallet_id=data["wallet_id"],
        amount=data["amount"],
    )

    await state.clear()

    if not success:
        await message.answer(
            f"❌ {result}",
            reply_markup=wallet_admin_menu(),
        )
        return

    await message.answer(
        "✅ Balans muvaffaqiyatli qo'shildi.",
        reply_markup=wallet_admin_menu(),
    )

@router.message(F.text == "➖ Balans ayirish")
async def remove_balance_start(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    data = await state.get_data()

    wallet_id = data.get("wallet_id")

    if not wallet_id:
        await message.answer(
            "❌ Avval Wallet qidiring.",
            reply_markup=wallet_admin_menu(),
        )
        return

    await state.set_state(
        WalletAdminState.remove_amount
    )

    await message.answer(
        "💸 Ayiriladigan summani kiriting.\n\n"
        "Minimal summa: <b>1 000 so'm</b>"
    )

@router.message(WalletAdminState.remove_amount)
async def remove_balance_amount(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    text = message.text.replace(" ", "").strip()

    if not text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(text)

    if amount < 1000:
        await message.answer(
            "❌ Minimal summa 1 000 so'm."
        )
        return

    data = await state.get_data()

    wallet_id = data.get("wallet_id")

    if not wallet_id:
        await state.clear()

        await message.answer(
            "❌ Sessiya tugagan.\n"
            "Walletni qaytadan qidiring.",
            reply_markup=wallet_admin_menu(),
        )
        return

    await state.update_data(
        amount=amount,
    )

    await state.set_state(
        WalletAdminState.confirm_remove
    )

    await message.answer(
        f"💸 Ayiriladigan summa: <b>{amount:,} so'm</b>\n\n"
        "Tasdiqlaysizmi?",
        reply_markup=wallet_confirm_menu(),
    )

@router.message(WalletAdminState.confirm_remove)
async def confirm_remove_balance(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    if message.text == "❌ Bekor qilish":
        await state.clear()

        await message.answer(
            "❌ Amal bekor qilindi.",
            reply_markup=wallet_admin_menu(),
        )
        return

    if message.text != "✅ Tasdiqlash":
        await message.answer(
            "❌ Tugmalardan foydalaning."
        )
        return

    data = await state.get_data()

    success, result = await admin_remove_balance(
        wallet_id=data["wallet_id"],
        amount=data["amount"],
    )

    await state.clear()

    if not success:
        await message.answer(
            f"❌ {result}",
            reply_markup=wallet_admin_menu(),
        )
        return

    try:
        await message.bot.send_message(
            result["telegram_id"],
            "💸 Hisobingizdan admin tomonidan mablag' ayirildi.\n\n"
            f"➖ Summa: <b>{data['amount']:,} so'm</b>\n"
            f"💰 Yangi balans: <b>{result['balance']:,} so'm</b>",
        )
    except Exception:
        pass

    await message.answer(
        "✅ Balans muvaffaqiyatli ayirildi.\n\n"
        f"👤 {result['full_name']}\n"
        f"🆔 <code>{result['wallet_id']}</code>\n"
        f"💰 Yangi balans: <b>{result['balance']:,} so'm</b>",
        reply_markup=wallet_admin_menu(),
    )

@router.message(F.text == "♻️ Balansni o'rnatish")
async def set_balance_start(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    data = await state.get_data()

    wallet_id = data.get("wallet_id")

    if not wallet_id:
        await message.answer(
            "❌ Avval Wallet qidiring.",
            reply_markup=wallet_admin_menu(),
        )
        return

    await state.set_state(
        WalletAdminState.set_amount
    )

    await message.answer(
        "💰 Yangi balansni kiriting.\n\n"
        "Masalan: <b>500000</b>"
    )


@router.message(WalletAdminState.set_amount)
async def set_balance_amount(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    text = message.text.replace(" ", "").strip()

    if not text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(text)

    if amount < 0:
        await message.answer(
            "❌ Noto'g'ri summa."
        )
        return

    await state.update_data(
        amount=amount,
    )

    await state.set_state(
        WalletAdminState.confirm_set
    )

    await message.answer(
        f"💰 Yangi balans: <b>{amount:,} so'm</b>\n\n"
        "Tasdiqlaysizmi?",
        reply_markup=wallet_confirm_menu(),
    )

@router.message(WalletAdminState.confirm_set)
async def confirm_set_balance(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    if message.text == "❌ Bekor qilish":
        await state.clear()

        await message.answer(
            "❌ Amal bekor qilindi.",
            reply_markup=wallet_admin_menu(),
        )
        return

    if message.text != "✅ Tasdiqlash":
        await message.answer(
            "❌ Tugmalardan foydalaning."
        )
        return

    data = await state.get_data()

    success, result = await admin_set_balance(
        wallet_id=data["wallet_id"],
        amount=data["amount"],
    )

    await state.clear()

    if not success:
        await message.answer(
            f"❌ {result}",
            reply_markup=wallet_admin_menu(),
        )
        return

    try:
        await message.bot.send_message(
            result["telegram_id"],
            "♻️ Hisobingiz admin tomonidan yangilandi.\n\n"
            f"💰 Yangi balans: <b>{result['balance']:,} so'm</b>",
        )
    except Exception:
        pass

    await message.answer(
        "✅ Balans muvaffaqiyatli o'rnatildi.\n\n"
        f"👤 {result['full_name']}\n"
        f"🆔 <code>{result['wallet_id']}</code>\n"
        f"💰 Yangi balans: <b>{result['balance']:,} so'm</b>",
        reply_markup=wallet_admin_menu(),
    )

@router.message(F.text == "🔒 Walletni bloklash")
async def block_wallet(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    data = await state.get_data()
    wallet_id = data.get("wallet_id")

    if not wallet_id:
        await message.answer(
            "❌ Avval Wallet qidiring.",
            reply_markup=wallet_admin_menu(),
        )
        return

    async with SessionLocal() as session:
        user = await session.scalar(
            select(User).where(
                User.wallet_id == wallet_id
            )
        )

        if user is None:
            await message.answer("❌ Wallet topilmadi.")
            return

        user.wallet_status = "blocked"
        await session.commit()

    await message.answer(
        "🔒 Wallet muvaffaqiyatli bloklandi.",
        reply_markup=wallet_actions_menu(),
    )


@router.message(F.text == "🔓 Walletni ochish")
async def unblock_wallet(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    data = await state.get_data()
    wallet_id = data.get("wallet_id")

    if not wallet_id:
        await message.answer(
            "❌ Avval Wallet qidiring.",
            reply_markup=wallet_admin_menu(),
        )
        return

    async with SessionLocal() as session:
        user = await session.scalar(
            select(User).where(
                User.wallet_id == wallet_id
            )
        )

        if user is None:
            await message.answer("❌ Wallet topilmadi.")
            return

        user.wallet_status = "active"
        await session.commit()

    await message.answer(
        "🔓 Wallet muvaffaqiyatli ochildi.",
        reply_markup=wallet_actions_menu(),
    )
