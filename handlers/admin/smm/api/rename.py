from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

from services.service_service import (
    get_service,
    rename_service,
)

from keyboards.inline.service_detail import (
    service_detail_keyboard,
)

router = Router()


class RenameServiceState(StatesGroup):
    waiting_name = State()


@router.callback_query(F.data.startswith("service_name:"))
async def rename_start(
    callback: CallbackQuery,
    state: FSMContext,
):
    service_id = int(callback.data.split(":")[1])

    await state.update_data(
        service_id=service_id,
    )

    await state.set_state(
        RenameServiceState.waiting_name,
    )

    service = await get_service(service_id)

    await callback.message.answer(
        "✏️ Yangi ko'rinadigan nomni kiriting.\n\n"
        f"Hozirgi:\n<b>{service.display_name or service.name}</b>"
    )

    await callback.answer()


@router.message(RenameServiceState.waiting_name)
async def rename_save(
    message: Message,
    state: FSMContext,
):
    data = await state.get_data()

    service_id = data["service_id"]

    await rename_service(
        service_id,
        message.text.strip(),
    )

    service = await get_service(service_id)

    display_name = service.display_name or service.name

    await message.answer(
        f"✅ Nom yangilandi.\n\n"
        f"📦 <b>{display_name}</b>",
        reply_markup=service_detail_keyboard(
            service.id,
            service.is_public,
        ),
    )

    await state.clear()
