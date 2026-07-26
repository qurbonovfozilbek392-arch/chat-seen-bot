from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from states.api import ApiState

from services.service_service import (
    get_api_service,
    create_manual_service,
    service_exists,
)

from keyboards.inline.confirm_add_service import (
    confirm_add_service_keyboard,
    service_added_keyboard,
)

router = Router()

@router.callback_query(
    F.data.startswith("service_add:")
)
async def service_add(
    callback: CallbackQuery,
    state: FSMContext,
):
    api_id = int(callback.data.split(":")[1])

    await state.clear()

    await state.update_data(
        api_id=api_id,
    )

    await state.set_state(
        ApiState.waiting_service_id,
    )

    await callback.message.answer(
        "🆔 Xizmat ID sini yuboring.\n\n"
        "Masalan:\n"
        "<code>1562</code>"
    )

    await callback.answer()


@router.message(ApiState.waiting_service_id)
async def service_id(
    message: Message,
    state: FSMContext,
):
    try:
        service_id = int(message.text)
    except ValueError:
        await message.answer(
            "❌ ID noto'g'ri."
        )
        return

    data = await state.get_data()

    service = await get_api_service(
        data["api_id"],
        service_id,
    )

    if not service:
        await message.answer(
            "❌ API da bunday xizmat topilmadi."
        )
        return

    await state.update_data(
        api_service=service,
    )

    text = (
        "📦 <b>Xizmat topildi</b>\n\n"
        f"🆔 {service['service']}\n"
        f"📂 {service['category']}\n\n"
        f"{service['name']}\n\n"
        f"💰 API narxi: {service['rate']}"
    )

    await message.answer(
        text,
        reply_markup=confirm_add_service_keyboard(
            data["api_id"],
            service_id,
        ),
    )

@router.callback_query(
    F.data.startswith("service_confirm:")
)
async def service_confirm(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = await state.get_data()

    if "api_service" not in data:
        await callback.answer(
            "Ma'lumot topilmadi.",
            show_alert=True,
        )
        return

    service = await create_manual_service(
        api_id=data["api_id"],
        data=data["api_service"],
    )

    api_id = data["api_id"]

    await state.clear()

    await callback.message.edit_text(
        "✅ Xizmat muvaffaqiyatli qo'shildi.\n\n"
        f"🆔 {service.service_id}\n"
        f"📦 {service.name}\n\n"
        "🔴 Holati: Sotuvda emas.\n"
        "💰 Narxini va holatini admin panel orqali o'zgartirishingiz mumkin.",
    reply_markup=service_added_keyboard(api_id),
    )

    await callback.answer()

@router.callback_query(
    F.data.startswith("service_confirm:")
)
async def service_confirm(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = await state.get_data()

    if "api_service" not in data:
        await callback.answer(
            "❌ Ma'lumot topilmadi.",
            show_alert=True,
        )
        return

    exists = await service_exists(
        data["api_id"],
        int(data["api_service"]["service"]),
    )

    if exists:
        await callback.answer(
            "❌ Bu xizmat avval qo'shilgan.",
            show_alert=True,
        )
        return

    service = await create_manual_service(
        api_id=data["api_id"],
        data=data["api_service"],
    )

    api_id = data["api_id"]

    await state.clear()

    await callback.message.edit_text(
        "✅ Xizmat muvaffaqiyatli qo'shildi.\n\n"
        f"🆔 {service.service_id}\n"
        f"📦 {service.name}\n\n"
        "🔴 Holati: Sotuvda emas.\n"
        "💰 Narxini va holatini admin panel orqali o'zgartirishingiz mumkin.",
        reply_markup=service_added_keyboard(api_id),
    )

    await callback.answer()

@router.callback_query(
    F.data.startswith("add_more_service:")
)
async def add_more_service(
    callback: CallbackQuery,
    state: FSMContext,
):
    api_id = int(callback.data.split(":")[1])

    await state.clear()

    await state.update_data(
        api_id=api_id,
    )

    await state.set_state(
        ApiState.waiting_service_id,
    )

    await callback.message.edit_text(
        "➕ Yangi xizmat qo'shish\n\n"
        "🆔 API xizmat ID sini yuboring.\n\n"
        "Masalan:\n"
        "<code>1562</code>"
    )

    await callback.answer()

@router.callback_query(F.data.startswith("add_more_service:"))
async def add_more_service(
    callback: CallbackQuery,
    state: FSMContext,
):
    api_id = int(callback.data.split(":")[1])

    await state.clear()

    await state.update_data(
        api_id=api_id,
    )

    await state.set_state(
        ApiState.waiting_service_id,
    )

    await callback.message.edit_text(
        "🆔 Yangi xizmat ID sini yuboring.\n\n"
        "Masalan:\n"
        "<code>1562</code>"
    )

    await callback.answer()
