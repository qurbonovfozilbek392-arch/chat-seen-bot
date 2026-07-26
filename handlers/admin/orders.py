from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS

from services.order_service import (
    get_orders_statistics,
    find_order,
    get_last_20_orders
)

from keyboards.reply.orders_menu import (
    orders_menu,
)

from aiogram.fsm.context import FSMContext

from states.orders import OrderSearchState

router = Router()


@router.message(F.text == "📋 Buyurtmalar")
async def orders_panel(message: Message):
    if message.from_user.id not in ADMINS:
        return

    stats = await get_orders_statistics()

    await message.answer(
        (
            "📋 <b>BUYURTMALAR</b>\n"
            "━━━━━━━━━━━━━━━━━━\n\n"

            f"📦 Jami buyurtmalar: <b>{stats['total']}</b>\n"
            f"⏳ Kutilmoqda: <b>{stats['pending']}</b>\n"
            f"🚀 Jarayonda: <b>{stats['processing']}</b>\n"
            f"✅ Bajarilgan: <b>{stats['completed']}</b>\n"
            f"❌ Bekor qilingan: <b>{stats['cancelled']}</b>\n\n"

            "Kerakli amalni tanlang."
        ),
        reply_markup=orders_menu(),
    )


@router.message(F.text == "🔍 Buyurtma qidirish")
async def search_order(message: Message, state: FSMContext):
    if message.from_user.id not in ADMINS:
        return

    await state.set_state(
        OrderSearchState.waiting_for_query
    )

    await message.answer(
        "🔍 Buyurtma ID, API Order ID yoki Telegram ID yuboring."
    )

@router.message(F.text == "📄 So'nggi 20 buyurtma")
async def last_orders(message: Message):
    if message.from_user.id not in ADMINS:
        return

    orders = await get_last_20_orders()

    if not orders:
        await message.answer("📭 Buyurtmalar mavjud emas.")
        return

    text = "<b>📄 So'nggi 20 buyurtma</b>\n\n"

    for order in orders:
        text += (
            f"🆔 #{order.id} | {order.status}\n"
            f"👤 {order.telegram_id}\n"
            f"🛠 {order.service_name}\n"
            f"💰 {order.price}\n\n"
        )

    await message.answer(text)

@router.message(OrderSearchState.waiting_for_query)
async def process_search(message: Message, state: FSMContext):
    if message.from_user.id not in ADMINS:
        return

    order = await find_order(message.text.strip())

    if not order:
        await message.answer("❌ Buyurtma topilmadi.")
        await state.clear()
        return

    await message.answer(
        f"""
📦 <b>Buyurtma #{order.id}</b>

👤 Telegram ID: <code>{order.telegram_id}</code>
🛠 Xizmat: {order.service_name}
🔗 Link:
{order.link}

🔢 Miqdor: {order.quantity}
💰 Narx: {order.price}
📊 Holat: {order.status}

🆔 API Order ID:
<code>{order.api_order_id}</code>
"""
    )

    await state.clear()
