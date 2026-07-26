from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

from services.service_service import get_service
from states.order import OrderState

from keyboards.inline.order_confirm import (
    order_confirm_keyboard,
)

from services.transaction_service import pay_for_order
from services.order_service import create_order
from services.order_service import update_order_progress

from services.api_service import get_api
from services.api_client import ApiClient

from services.order_service import (
    create_order,
    update_api_order_id,
    update_order_status,
    update_order_progress,
)

from services.transaction_service import (
    pay_for_order,
    refund_order_payment,
)

from keyboards.inline.user_service_detail import user_service_detail_keyboard
from services.category_service import get_categories_by_platform
from services.platform_service import get_platform
from keyboards.inline.categories import categories_keyboard
from keyboards.inline.user_services import user_services_keyboard

from keyboards.inline.order_navigation import (
    order_navigation_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("order:")
)
async def order_start(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = callback.data.split(":")

    service_id = int(data[1])
    platform_id = int(data[2])
    category_index = int(data[3])

    service = await get_service(
        service_id,
    )

    if not service:
        await callback.answer(
            "❌ Xizmat topilmadi.",
            show_alert=True,
        )
        return

    await state.update_data(
        service_id=service.id,
        platform_id=platform_id,
        category_index=category_index,
    )

    await state.set_state(
        OrderState.waiting_link,
    )

    await callback.message.edit_text(
        f"📦 <b>{service.display_name or service.name}</b>\n\n"
        "🔗 Buyurtma havolasini yuboring.",

    reply_markup=order_navigation_keyboard(),
    )

    await callback.answer()

from aiogram.types import Message


@router.message(OrderState.waiting_link)
async def get_order_link(
    message: Message,
    state: FSMContext,
):
    link = message.text.strip()

    if not link:
        await message.answer(
            "❌ Havola yuborilmadi."
        )
        return

    if len(link) > 500:
        await message.answer(
            "❌ Havola juda uzun."
        )
        return

    valid = (
        link.startswith("https://")
        or link.startswith("http://")
        or link.startswith("t.me/")
        or link.startswith("https://t.me/")
        or link.startswith("instagram.com/")
        or link.startswith("https://instagram.com/")
        or link.startswith("www.instagram.com/")
        or link.startswith("youtube.com/")
        or link.startswith("https://youtube.com/")
        or link.startswith("youtu.be/")
        or link.startswith("https://youtu.be/")
        or link.startswith("facebook.com/")
        or link.startswith("https://facebook.com/")
        or link.startswith("x.com/")
        or link.startswith("https://x.com/")
    )

    if not valid:
        await message.answer(
            "❌ Havolani to'g'ri yuboring."
        )
        return

    data = await state.get_data()

    service = await get_service(
        data["service_id"],
    )

    if not service:
        await message.answer(
            "❌ Xizmat topilmadi."
        )
        await state.clear()
        return

    await state.update_data(
        link=link,
    )

    await state.set_state(
        OrderState.waiting_quantity,
    )

    await message.answer(
        "🔢 Buyurtma miqdorini kiriting.\n\n"
        f"📉 Minimal: <b>{service.min_order}</b> ta\n"
        f"📈 Maksimal: <b>{service.max_order}</b> ta\n\n"
        "Masalan: <code>1000</code>",

    reply_markup=order_navigation_keyboard(),
    )

@router.message(OrderState.waiting_quantity)
async def get_order_quantity(
    message: Message,
    state: FSMContext,
):
    if not message.text.isdigit():
        await message.answer(
            "❌ Miqdorni faqat son ko'rinishida kiriting."
        )
        return

    quantity = int(message.text)

    data = await state.get_data()

    service = await get_service(
        data["service_id"],
    )

    if not service:
        await state.clear()

        await message.answer(
            "❌ Xizmat topilmadi."
        )
        return

    if quantity < service.min_order:
        await message.answer(
            f"❌ Minimal miqdor: {service.min_order}"
        )
        return

    if quantity > service.max_order:
        await message.answer(
            f"❌ Maksimal miqdor: {service.max_order}"
        )
        return

    total = (service.user_rate * quantity) / 1000

    await state.update_data(
        quantity=quantity,
        total=total,
    )

    await state.set_state(
        OrderState.confirm_order,
    )

    await message.answer(
        f"📦 Xizmat: {service.display_name or service.name}\n\n"
        f"🔗 Link: {data['link']}\n"
        f"🔢 Miqdor: {quantity}\n"
        f"💰 Jami narx: {total:,.0f} UZS\n\n"
        "Buyurtmani tasdiqlaysizmi?",
    reply_markup=order_confirm_keyboard(),
    )

@router.callback_query(
    F.data == "order_confirm",
)
async def order_confirm(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = await state.get_data()

    service = await get_service(
        data["service_id"],
    )

    if not service:
        await state.clear()

        await callback.answer(
            "❌ Xizmat topilmadi.",
            show_alert=True,
        )
        return

    success, payment = await pay_for_order(
        callback.from_user.id,
        int(data["total"]),
    )

    if not success:
        await callback.answer(
            payment,
            show_alert=True,
        )
        return

    order = await create_order(
        telegram_id=callback.from_user.id,
        api_id=service.api_id,
        service_id=service.service_id,
        service_name=service.display_name or service.name,
        link=data["link"],
        quantity=data["quantity"],
        price=int(data["total"]),
    )

    api = await get_api(
        service.api_id,
    )

    if not api:

        await refund_order_payment(
            callback.from_user.id,
            int(data["total"]),
        )

        await update_order_status(
            order.id,
            "Cancelled",
        )

        await callback.message.edit_text(
            "❌ API topilmadi.\n\n"
            "💰 Mablag' wallet balansingizga qaytarildi."
        )

        await state.clear()
        await callback.answer()
        return

    client = ApiClient(
        api.api_url,
        api.api_key,
    )

    try:

        result = await client.create_order(
            service=service.service_id,
            link=data["link"],
            quantity=data["quantity"],
        )

    except Exception as e:

        await refund_order_payment(
            callback.from_user.id,
            int(data["total"]),
        )

        await update_order_status(
            order.id,
            "Cancelled",
        )

        await callback.message.edit_text(
            "❌ <b>Buyurtma yuborilmadi.</b>\n\n"
            f"⚠️ API xatosi:\n<code>{e}</code>\n\n"
            "💰 To'langan mablag' wallet balansingizga to'liq qaytarildi."
        )

        await state.clear()
        await callback.answer()
        return

    if not isinstance(result, dict):

        await refund_order_payment(
            callback.from_user.id,
            int(data["total"]),
        )

        await update_order_status(
            order.id,
            "Cancelled",
        )

        await callback.message.edit_text(
            "❌ API noto'g'ri javob qaytardi.\n\n"
            "💰 Mablag' wallet balansingizga qaytarildi."
        )

        await state.clear()
        await callback.answer()
        return

    api_order_id = (
        result.get("order")
        or result.get("id")
        or result.get("order_id")
    )

    if not api_order_id:

        await refund_order_payment(
            callback.from_user.id,
            int(data["total"]),
        )

        await update_order_status(
            order.id,
            "Cancelled",
        )

        await callback.message.edit_text(
            "❌ API buyurtma ID qaytarmadi.\n\n"
            "💰 Mablag'ingiz wallet balansiga qaytarildi."
        )

        await state.clear()
        await callback.answer()
        return

    await update_api_order_id(
        order.id,
        str(api_order_id),
    )

    await update_order_status(
        order.id,
        "Processing",
    )

    start_count = 0
    remains = data["quantity"]

    if isinstance(result, dict):
        try:
            start_count = int(
                result.get("start_count", 0)
            )
        except Exception:
            start_count = 0

        try:
            remains = int(
                result.get("remains", data["quantity"])
            )
        except Exception:
            remains = data["quantity"]

    await update_order_progress(
        order.id,
        status="Processing",
        start_count=start_count,
        remains=remains,
    )

    await state.clear()

    await callback.message.edit_text(
        "🎉 <b>Buyurtma qabul qilindi</b>\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        f"🆔 <b>Buyurtma ID</b>\n"
        f"<code>#{order.id}</code>\n\n"

        f"📦 <b>Xizmat</b>\n"
        f"{service.display_name or service.name}\n\n"

        f"🔢 <b>Miqdor</b>\n"
        f"{data['quantity']:,} ta\n\n"

        f"💰 <b>To'lov</b>\n"
        f"{int(data['total']):,} so'm\n\n"

        f"📅 <b>Buyurtma vaqti</b>\n"
        f"{order.created_at.strftime('%d.%m.%Y • %H:%M')}\n\n"

        "📊 <b>Holati</b>\n"
        "🔄 Jarayonda\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "✅ Buyurtmangiz muvaffaqiyatli qabul qilindi.\n"
        "Buyurtma API tizimiga yuborildi va bajarilish jarayoni boshlandi.\n\n"

        "📦 Buyurtma holatini <b>Buyurtmalarim</b> bo'limidan real vaqt rejimida kuzatishingiz mumkin.\n\n"

        "💙 <b>Chat Seen Bot ⚡️</b>"
    )

    await callback.answer(
        "✅ Buyurtma muvaffaqiyatli yuborildi."
    )

@router.callback_query(
    F.data == "order_cancel",
)
async def order_cancel(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = await state.get_data()

    service_id = data.get("service_id")

    platform_id = data.get("platform_id")
    category_index = data.get("category_index")

    await state.clear()

    if not service_id:
        await callback.message.edit_text(
            "❌ Buyurtma bekor qilindi."
        )
        await callback.answer()
        return

    service = await get_service(service_id)

    if not service:
        await callback.message.edit_text(
            "❌ Buyurtma bekor qilindi."
        )
        await callback.answer()
        return

    description = ""

    if service.description:
        description = (
            "\n\n"
            "━━━━━━━━━━━━━━━━━━\n\n"
            "📝 <b>Batafsil ma'lumot</b>\n\n"
            f"{service.description}"
        )

    text = (
        f"📦 <b>{service.display_name or service.name}</b>\n\n"
        f"🆔 ID: <code>{service.service_id}</code>\n"
        f"💰 Narxi: <b>{service.user_rate:,.0f} UZS</b>\n"
        f"📉 Minimal: <b>{service.min_order}</b>\n"
        f"📈 Maksimal: <b>{service.max_order}</b>\n"
        f"♻️ Refill: {'✅ Mavjud' if service.refill else '❌ Mavjud emas'}\n"
        f"🚀 DripFeed: {'✅ Mavjud' if service.dripfeed else '❌ Mavjud emas'}"
        f"{description}\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        "💙 <b>Chat Seen Bot ⚡️</b>"
    )

    await callback.message.edit_text(
        text,
        reply_markup=user_service_detail_keyboard(
            service.id,
            platform_id,
            category_index,
        ),
    )

    await callback.answer(
        "✅ Buyurtma bekor qilindi."
    )

from sqlalchemy import select
from aiogram.types import Message
from database.database import SessionLocal
from database.models.order import Order


@router.callback_query(F.data == "order_back_service")
async def order_back_service(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = await state.get_data()

    service = await get_service(data["service_id"])

    if not service:
        await callback.answer(
            "❌ Xizmat topilmadi.",
            show_alert=True,
        )
        return

    description = ""

    if service.description:
        description = (
            "\n\n━━━━━━━━━━━━━━━━━━\n\n"
            "📝 <b>Batafsil ma'lumot</b>\n\n"
            f"{service.description}"
        )

    text = (
        f"📦 <b>{service.display_name or service.name}</b>\n\n"
        f"🆔 ID: <code>{service.service_id}</code>\n"
        f"💰 Narxi: <b>{service.user_rate:,.0f} UZS</b>\n"
        f"📉 Minimal: <b>{service.min_order}</b>\n"
        f"📈 Maksimal: <b>{service.max_order}</b>\n"
        f"♻️ Refill: {'✅ Mavjud' if service.refill else '❌ Mavjud emas'}\n"
        f"🚀 DripFeed: {'✅ Mavjud' if service.dripfeed else '❌ Mavjud emas'}"
        f"{description}"
    )

    await callback.message.edit_text(
        text,
        reply_markup=user_service_detail_keyboard(service.id),
    )

    await callback.answer()


@router.callback_query(F.data == "order_back_categories")
async def order_back_categories(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = await state.get_data()

    platform = await get_platform(data["platform_id"])

    categories = await get_categories_by_platform(
        platform.name,
    )

    await callback.message.edit_text(
        "📂 <b>Kategoriyalarni tanlang</b>",
        reply_markup=categories_keyboard(
            platform.id,
            categories,
        ),
    )

    await callback.answer()
