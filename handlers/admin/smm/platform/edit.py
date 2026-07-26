from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from services.platform_service import get_platform

from states.platform import PlatformState

router = Router()


@router.callback_query(F.data.startswith("platform_edit:"))
async def edit_platform(callback: CallbackQuery, state: FSMContext):
    platform_id = int(callback.data.split(":")[1])

    platform = await get_platform(platform_id)

    if not platform:
        await callback.answer(
            "❌ Platforma topilmadi.",
            show_alert=True,
        )
        return

    await state.update_data(
        platform_id=platform.id,
    )

    await state.set_state(
        PlatformState.edit_name,
    )

    await callback.message.answer(
        f"📝 Yangi platforma nomini kiriting.\n\n"
        f"Hozirgi nomi: <b>{platform.name}</b>"
    )

    await callback.answer()


@router.message(PlatformState.edit_name)
async def save_platform_name(message: Message, state: FSMContext):
    data = await state.get_data()

    platform = await get_platform(
        data["platform_id"],
    )

    platform.name = message.text.strip()

    from database.database import SessionLocal

    async with SessionLocal() as session:
        db_platform = await session.get(
            type(platform),
            platform.id,
        )

        db_platform.name = platform.name

        await session.commit()

    await state.clear()

    await message.answer(
        "✅ Platforma nomi muvaffaqiyatli yangilandi."
    )
