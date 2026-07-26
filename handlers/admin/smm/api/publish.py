from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.service_service import (
    get_service,
    publish_service,
    unpublish_service,
)
from keyboards.inline.service_detail import (
    service_detail_keyboard,
)

router = Router()


async def show_service(callback: CallbackQuery, service):
    display_name = service.display_name or service.name

    await callback.message.edit_text(
        f"🆔 <b>{service.service_id}</b>\n\n"
        f"📦 <b>{display_name}</b>\n\n"
        f"📂 Kategoriya: <b>{service.category}</b>\n"
        f"💰 API narxi: <b>{service.rate}</b>\n"
        f"💵 Sotuv narxi: <b>{service.user_rate}</b>\n"
        f"📉 Minimal: <b>{service.min_order}</b>\n"
        f"📈 Maksimal: <b>{service.max_order}</b>\n"
        f"♻️ Refill: <b>{'✅ Mavjud' if service.refill else '❌ Mavjud emas'}</b>\n"
        f"🚀 DripFeed: <b>{'✅ Mavjud' if service.dripfeed else '❌ Mavjud emas'}</b>\n"
        f"📌 Sotuv holati: <b>{'🟢 Sotuvda' if service.is_public else '🔴 Sotuvda emas'}</b>\n"
        f"👁️ Ko'rinadigan nom: <b>{display_name}</b>",
        reply_markup=service_detail_keyboard(
            service.id,
            service.is_public,
        ),
    )


@router.callback_query(F.data.startswith("service_publish:"))
async def service_publish(callback: CallbackQuery):
    service_id = int(callback.data.split(":")[1])

    await publish_service(service_id)

    service = await get_service(service_id)

    await show_service(callback, service)

    await callback.answer("✅ Xizmat sotuvga chiqarildi.")


@router.callback_query(F.data.startswith("service_unpublish:"))
async def service_unpublish(callback: CallbackQuery):
    service_id = int(callback.data.split(":")[1])

    await unpublish_service(service_id)

    service = await get_service(service_id)

    await show_service(callback, service)

    await callback.answer("✅ Xizmat sotuvdan olindi.")
