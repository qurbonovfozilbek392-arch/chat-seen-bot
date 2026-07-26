from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from config import ADMINS

from services.user_service import (
    get_users_statistics,
    search_user,
    get_last_20_users,
)

from services.order_service import get_user_orders_count
from services.transaction_service import get_user_transactions_count

from keyboards.reply.users_menu import users_menu
from states.users import UserSearchState

router = Router()


@router.message(F.text == "👥 Foydalanuvchilar")
async def users_panel(message: Message):
    if message.from_user.id not in ADMINS:
        return

    stats = await get_users_statistics()

    await message.answer(
        (
            "👥 <b>FOYDALANUVCHILAR</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            f"👤 Jami: <b>{stats['total']}</b>\n"
            f"⭐ Premium: <b>{stats['premium']}</b>\n"
            f"👮 Admin: <b>{stats['admins']}</b>\n"
            f"🚫 Ban: <b>{stats['banned']}</b>\n\n"
            "Kerakli amalni tanlang."
        ),
        reply_markup=users_menu(),
    )


@router.message(F.text == "🔍 Foydalanuvchi qidirish")
async def search_user_start(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    await state.set_state(
        UserSearchState.waiting_for_query
    )

    await message.answer(
        "🔍 Telegram ID, username yoki Wallet ID yuboring."
    )


@router.message(UserSearchState.waiting_for_query)
async def process_user_search(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    query = message.text.strip()

    user = await search_user(query)

    if not user:
        await message.answer(
            "❌ Foydalanuvchi topilmadi."
        )
        await state.clear()
        return

    orders_count = await get_user_orders_count(
        user.telegram_id
    )

    transactions_count = (
        await get_user_transactions_count(
            user.telegram_id
        )
    )

    await message.answer(
        f"""
👤 <b>FOYDALANUVCHI</b>

🆔 Telegram ID:
<code>{user.telegram_id}</code>

👤 Ism:
{user.full_name}

📛 Username:
@{user.username if user.username else "—"}

💼 Wallet:
<code>{user.wallet_id}</code>

💰 Balans:
{user.balance}

⭐ Premium:
{"✅" if user.is_premium else "❌"}

👮 Admin:
{"✅" if user.is_admin else "❌"}

🚫 Ban:
{"✅" if user.is_banned else "❌"}

🌐 Til:
{user.language}

🎂 Tug'ilgan sana:
{user.birth_date.strftime("%d.%m.%Y") if user.birth_date else "—"}

🗓 Ro'yxatdan o'tgan:
{user.created_at.strftime("%d.%m.%Y %H:%M") if user.created_at else "—"}

📦 Buyurtmalar:
{orders_count}

💳 Tranzaksiyalar:
{transactions_count}
"""
    )

    await state.clear()

@router.message(F.text == "📄 So'nggi 20 foydalanuvchi")
async def last_users(message: Message):
    if message.from_user.id not in ADMINS:
        return

    users = await get_last_20_users()

    if not users:
        await message.answer(
            "📭 Foydalanuvchilar mavjud emas."
        )
        return

    text = "<b>📄 So'nggi 20 foydalanuvchi</b>\n\n"

    for user in users:
        premium = "⭐" if user.is_premium else "—"

        text += (
            f"🆔 {user.telegram_id}\n"
            f"👤 {user.full_name}\n"
            f"💼 {user.wallet_id or '—'}\n"
            f"💰 {user.balance}\n"
            f"{premium}\n"
            f"━━━━━━━━━━━━━━\n"
        )

    await message.answer(text)
