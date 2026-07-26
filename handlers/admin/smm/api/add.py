from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from config import ADMINS

from states.api import ApiState

from services.api_service import (
    create_api,
)

from services.api_client import (
    test_connection,
)

from services.sync_services import (
    sync_api_services,
)

from keyboards.reply.smm_admin_menu import smm_admin_menu

router = Router()


@router.message(F.text == "➕ API qo'shish")
async def add_api_start(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    await state.clear()

    await state.set_state(
        ApiState.waiting_url,
    )

    await message.answer(
        "🌐 API URL manzilini yuboring.\n\n"
        "Masalan:\n"
        "https://panel.com/api/v2"
    )

@router.message(
    ApiState.waiting_url,
)
async def api_url(
    message: Message,
    state: FSMContext,
):
    url = message.text.strip()

    if not (
        url.startswith("http://")
        or url.startswith("https://")
    ):
        await message.answer(
            "❌ API URL noto'g'ri.\n\n"
            "Masalan:\n"
            "https://panel.com/api/v2"
        )
        return

    await state.update_data(
        api_url=url,
    )

    await state.set_state(
        ApiState.waiting_key,
    )

    await message.answer(
        "🔑 API KEY ni yuboring."
    )

@router.message(ApiState.waiting_key)
async def api_key(
    message: Message,
    state: FSMContext,
):
    data = await state.get_data()

    await message.answer(
        "⏳ API tekshirilmoqda..."
    )

    result = await test_connection(
        api_url=data["api_url"],
        api_key=message.text.strip(),
    )

    if not result["success"]:
        await message.answer(
            "❌ API tekshirilmadi.\n\n"
            f"{result['error']}"
        )
        return

    await create_api(
        name=result["name"],
        api_url=data["api_url"],
        api_key=message.text.strip(),
        currency=result["currency"],
    )

    await state.clear()

    await message.answer(
        "✅ API muvaffaqiyatli qo'shildi.\n\n"
        f"🌐 Panel: <b>{result['name']}</b>\n"
        f"💰 Balans: <b>{result['balance']} {result['currency']}</b>\n\n"
        "📦 Xizmatlar avtomatik import qilinmaydi.\n"
        "➕ Kerakli xizmatlarni admin panel orqali ID bo'yicha qo'shing.",
        reply_markup=smm_admin_menu(),
    )
