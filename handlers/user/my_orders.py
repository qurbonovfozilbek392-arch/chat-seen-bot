from aiogram import Router, F
from aiogram.types import Message

from services.order_service import get_user_orders
from keyboards.inline.user_orders import user_orders_keyboard
from utils.datetime import (
    uzbek_now,
)

router = Router()


async def show_orders(message: Message, telegram_id: int):
    orders = await get_user_orders(telegram_id)

    if not orders:
        await message.answer(
            "📦 <b>Buyurtmalarim</b>\n\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "📭 Siz hali birorta buyurtma bermagansiz.\n\n"
            "💡 Buyurtma berish uchun <b>📦 Xizmatlar</b> bo'limidan foydalaning."
        )
        return

    completed = sum(
        1 for order in orders
        if order.status == "Completed"
    )

    processing = sum(
        1 for order in orders
        if order.status in (
            "Processing",
            "In progress",
        )
    )

    pending = sum(
        1 for order in orders
        if order.status == "Pending"
    )

    partial = sum(
        1 for order in orders
        if order.status == "Partial"
    )

    cancelled = sum(
        1 for order in orders
        if order.status == "Cancelled"
    )

    text = (
        "📦 <b>Buyurtmalarim</b>\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        f"📊 <b>Jami buyurtmalar:</b> {len(orders)} ta\n"
        f"🟢 <b>Bajarilgan:</b> {completed}\n"
        f"🔵 <b>Jarayonda:</b> {processing}\n"
        f"🟡 <b>Kutilmoqda:</b> {pending}\n"
        f"🟠 <b>Qisman:</b> {partial}\n"
        f"❌ <b>Bekor qilingan:</b> {cancelled}\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "🕒 <b>Oxirgi yangilanish:</b>\n"
        f"{uzbek_now().strftime('%d.%m.%Y • %H:%M')}\n\n"

        "👇 <b>Quyidagi tugmalardan kerakli buyurtmani tanlang.</b>"
    )

    if hasattr(message, "edit_text"):
        try:
            await message.edit_text(
                text,
                reply_markup=user_orders_keyboard(
                    orders
                ),
            )
            return
        except Exception:
            pass

    await message.answer(
        text,
        reply_markup=user_orders_keyboard(
            orders
        ),
    )


@router.message(F.text == "📦 Buyurtmalarim")
async def my_orders(message: Message):
    await show_orders(
        message,
        message.from_user.id,
    )

from aiogram.types import CallbackQuery


@router.callback_query(F.data == "orders_refresh")
async def refresh_orders(callback: CallbackQuery):
    await show_orders(
        callback.message,
        callback.from_user.id,
    )
    await callback.answer(
        "🔄 Buyurtmalar yangilandi."
    )


@router.callback_query(F.data == "orders_home")
async def orders_home(callback: CallbackQuery):
    await callback.message.delete()
    await callback.answer()
