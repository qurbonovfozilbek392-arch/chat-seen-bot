from aiogram import Router, F
from aiogram.types import CallbackQuery, Message

from utils.datetime import uzbek_time
from services.order_service import get_order
from keyboards.inline.order_detail import order_detail_keyboard

router = Router()


STATUS_MAP = {
    "Pending": "🟡 Kutilmoqda",
    "Processing": "🔵 Jarayonda",
    "In progress": "🔵 Jarayonda",
    "Completed": "🟢 Bajarildi",
    "Partial": "🟠 Qisman bajarildi",
    "Cancelled": "❌ Bekor qilindi",
}


async def show_order_detail(
    message: Message,
    order_id: int,
):
    order = await get_order(order_id)

    if not order:
        await message.answer(
            "❌ Buyurtma topilmadi."
        )
        return

    status = STATUS_MAP.get(
        order.status,
        order.status,
    )

    delivered = max(
        order.quantity - order.remains,
        0,
    )

    text = (
        "📦 <b>Buyurtma tafsiloti</b>\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        f"🆔 <b>ID:</b> <code>#{order.id}</code>\n"
        f"📊 <b>Holati:</b> {status}\n\n"

        f"📦 <b>Xizmat</b>\n"
        f"{order.service_name}\n\n"

        f"🔗 <b>Havola</b>\n"
        f"<code>{order.link}</code>\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        f"📈 <b>Miqdor:</b> {order.quantity:,} ta\n"
        f"🚀 <b>Boshlanish:</b> {order.start_count:,}\n"
        f"✅ <b>Yetkazildi:</b> {delivered:,}\n"
        f"📉 <b>Qolgan:</b> {order.remains:,}\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        f"💰 <b>Narxi:</b> {int(order.price):,} so'm\n"
        f"🕒 <b>Buyurtma vaqti:</b>\n"
        f"{uzbek_time(order.created_at).strftime('%d.%m.%Y • %H:%M')}\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "ℹ️ <b>Ma'lumot</b>\n"
        "Buyurtma holati avtomatik kuzatiladi.\n"
        "Holat o'zgarsa sizga darhol xabar yuboriladi.\n\n"

        "<blockquote>Chat Seen Bot ⚡️</blockquote>"
    )

    if hasattr(
        message,
        "edit_text",
    ):
        try:
            await message.edit_text(
                text,
                reply_markup=order_detail_keyboard(
                    order.id,
                ),
            )
            return
        except Exception:
            pass

    await message.answer(
        text,
        reply_markup=order_detail_keyboard(
            order.id,
        ),
    )


@router.callback_query(
    F.data.startswith("user_order:")
)
async def order_detail(
    callback: CallbackQuery,
):
    order_id = int(
        callback.data.split(":")[1]
    )

    await show_order_detail(
        callback.message,
        order_id,
    )

    await callback.answer()
