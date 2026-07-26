from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards.reply.main_menu import main_menu

from handlers.user.my_orders import show_orders
from handlers.user.order_detail import show_order_detail

from services.order_status_service import refresh_order


router = Router()


@router.callback_query(F.data == "orders_back")
async def orders_back(callback: CallbackQuery):
    await callback.message.delete()

    await show_orders(
        callback.message,
        callback.from_user.id,
    )

    await callback.answer()


@router.callback_query(F.data == "orders_home")
async def orders_home(callback: CallbackQuery):
    await callback.message.delete()

    await callback.message.answer(
        "🏠 <b>Bosh menyu</b>",
        reply_markup=main_menu(),
    )

    await callback.answer()


@router.callback_query(F.data.startswith("order_refresh:"))
async def order_refresh(callback: CallbackQuery):
    order_id = int(
        callback.data.split(":")[1]
    )

    result = await refresh_order(order_id)

    if result is None:
        await callback.answer(
            "❌ Buyurtma topilmadi.",
            show_alert=True,
        )
        return

    await show_order_detail(
        callback.message,
        result["order"].id,
    )

    if result["changed"]:
        await callback.answer(
            "✅ Buyurtma holati yangilandi."
        )
    else:
        await callback.answer(
            "ℹ️ Hozircha o'zgarish aniqlanmadi."
        )
