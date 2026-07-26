from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.api_service import (
    get_api,
    update_api_balance,
)

from services.api_client import ApiClient
from services.service_service import sync_services

from database.database import SessionLocal

router = Router()


@router.callback_query(
    F.data.startswith("api_sync:")
)
async def sync_api_handler(
    callback: CallbackQuery,
):
    api_id = int(
        callback.data.split(":")[1]
    )

    api = await get_api(
        api_id,
    )

    if not api:
        await callback.answer(
            "❌ API topilmadi.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        "⏳ API sinxronlanmoqda...\n\n"
        "Iltimos kuting."
    )

    client = ApiClient(
        api_url=api.api_url,
        api_key=api.api_key,
    )

    try:
        balance = await client.get_balance()

        services = await client.get_services()

    except Exception as error:

        await callback.message.edit_text(
            "❌ API bilan bog'lanib bo'lmadi.\n\n"
            f"<code>{error}</code>"
        )

        await callback.answer()

        return

    if not isinstance(services, list):

        await callback.message.edit_text(
            "❌ API xizmatlar ro'yxatini qaytarmadi."
        )

        await callback.answer()

        return

    async with SessionLocal() as session:

        await sync_services(
            session=session,
            api_id=api.id,
            services=services,
        )

    try:
        balance_value = int(
            float(
                balance.get(
                    "balance",
                    0,
                )
            )
        )

    except Exception:
        balance_value = 0

    await update_api_balance(
        api.id,
        balance_value,
    )

    await callback.message.edit_text(
        "✅ API muvaffaqiyatli yangilandi.\n\n"
        f"🌐 <b>{api.name}</b>\n"
        f"💰 Balans: <b>{balance_value} {api.currency}</b>\n"
        f"📦 Sinxronlangan xizmatlar: <b>{len(services)}</b>"
    )

    await callback.answer()
