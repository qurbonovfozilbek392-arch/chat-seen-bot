from aiogram import Router, F
from aiogram.types import (
    CallbackQuery,
    Message,
)
from aiogram.fsm.context import FSMContext

from states.api import ApiState

from services.service_service import (
    get_service,
    update_user_rate,
    rename_service,
    update_sort_order,
    update_service_description,
)

router = Router()


@router.callback_query(
    F.data.startswith("service_price:")
)
async def service_price(
    callback: CallbackQuery,
    state: FSMContext,
):
    service_id = int(
        callback.data.split(":")[1]
    )

    await state.clear()

    await state.update_data(
        service_id=service_id,
    )

    await state.set_state(
        ApiState.waiting_service_price,
    )

    service = await get_service(
        service_id,
    )

    await callback.message.answer(
        f"🆔 {service.service_id}\n\n"
        f"📦 {service.display_name or service.name}\n\n"
        f"💰 Hozirgi narx: "
        f"<b>{service.user_rate}</b>\n\n"
        "💵 Yangi sotuv narxini kiriting."
    )

    await callback.answer()

@router.message(
    ApiState.waiting_service_price,
)
async def save_service_price(
    message: Message,
    state: FSMContext,
):
    try:
        price = float(
            message.text.replace(",", ".")
        )

        if price < 0:
            raise ValueError

    except ValueError:
        await message.answer(
            "❌ Narxni to'g'ri kiriting."
        )
        return

    data = await state.get_data()

    success = await update_user_rate(
        data["service_id"],
        price,
    )

    await state.clear()

    if not success:
        await message.answer(
            "❌ Xizmat topilmadi."
        )
        return

    service = await get_service(
        data["service_id"],
    )

    await message.answer(
        "✅ Sotuv narxi muvaffaqiyatli saqlandi.\n\n"
        f"📦 <b>{service.display_name or service.name}</b>\n"
        f"💰 Yangi narx: <b>{service.user_rate}</b>"
    )

@router.callback_query(
    F.data.startswith("service_name:")
)
async def service_name(
    callback: CallbackQuery,
    state: FSMContext,
):
    service_id = int(
        callback.data.split(":")[1]
    )

    await state.clear()

    await state.update_data(
        service_id=service_id,
    )

    await state.set_state(
        ApiState.waiting_service_name,
    )

    service = await get_service(
        service_id,
    )

    await callback.message.answer(
        "✏️ Yangi xizmat nomini kiriting.\n\n"
        f"Hozirgi nom:\n"
        f"<b>{service.display_name or service.name}</b>"
    )

    await callback.answer()


@router.message(
    ApiState.waiting_service_name,
)
async def save_service_name(
    message: Message,
    state: FSMContext,
):
    name = message.text.strip()

    if len(name) < 2:
        await message.answer(
            "❌ Nomi juda qisqa."
        )
        return

    data = await state.get_data()

    success = await rename_service(
        data["service_id"],
        name,
    )

    await state.clear()

    if not success:
        await message.answer(
            "❌ Xizmat topilmadi."
        )
        return

    await message.answer(
        "✅ Xizmat nomi muvaffaqiyatli yangilandi."
    )

@router.callback_query(
    F.data.startswith("service_sort:")
)
async def service_sort(
    callback: CallbackQuery,
    state: FSMContext,
):
    service_id = int(
        callback.data.split(":")[1]
    )

    await state.clear()

    await state.update_data(
        service_id=service_id,
    )

    await state.set_state(
        ApiState.waiting_service_sort,
    )

    service = await get_service(
        service_id,
    )

    await callback.message.answer(
        "↕️ Yangi tartib raqamini kiriting.\n\n"
        f"📦 {service.display_name or service.name}\n"
        f"Hozirgi tartib: <b>{service.sort_order}</b>"
    )

    await callback.answer()


@router.message(
    ApiState.waiting_service_sort,
)
async def save_service_sort(
    message: Message,
    state: FSMContext,
):
    try:
        sort_order = int(message.text)

    except ValueError:
        await message.answer(
            "❌ Faqat butun son kiriting."
        )
        return

    data = await state.get_data()

    success = await update_sort_order(
        data["service_id"],
        sort_order,
    )

    await state.clear()

    if not success:
        await message.answer(
            "❌ Xizmat topilmadi."
        )
        return

    await message.answer(
        "✅ Tartib muvaffaqiyatli saqlandi."
    )

@router.callback_query(
    F.data.startswith("service_description:")
)
async def service_description(
    callback: CallbackQuery,
    state: FSMContext,
):
    service_id = int(
        callback.data.split(":")[1]
    )

    await state.clear()

    await state.update_data(
        service_id=service_id,
    )

    await state.set_state(
        ApiState.waiting_service_description,
    )

    service = await get_service(service_id)

    text = service.description or "Tavsif mavjud emas."

    await callback.message.answer(
        "📝 Xizmat tavsifini yuboring.\n\n"
        f"Hozirgi tavsif:\n\n{text}"
    )

    await callback.answer()


@router.message(
    ApiState.waiting_service_description,
)
async def save_service_description(
    message: Message,
    state: FSMContext,
):
    description = message.text.strip()

    data = await state.get_data()

    success = await update_service_description(
        data["service_id"],
        description,
    )

    await state.clear()

    if not success:
        await message.answer(
            "❌ Xizmat topilmadi."
        )
        return

    await message.answer(
        "✅ Tavsif muvaffaqiyatli saqlandi."
    )
