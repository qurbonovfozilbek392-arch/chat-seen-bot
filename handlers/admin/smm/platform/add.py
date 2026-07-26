from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from config import ADMINS

from states.platform import PlatformState

from services.platform_service import (
    create_platform,
    get_platform_by_name,
)

from keyboards.reply.smm_admin_menu import smm_admin_menu

router = Router()


@router.message(F.text == "➕ Platforma qo'shish")
async def add_platform_start(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    await state.set_state(
        PlatformState.waiting_name,
    )

    await message.answer(
        "📱 Platforma nomini kiriting.\n\n"
        "Masalan:\n"
        "Telegram\n"
        "Instagram\n"
        "TikTok"
    )


@router.message(
    PlatformState.waiting_name,
)
async def platform_name(
    message: Message,
    state: FSMContext,
):
    name = message.text.strip()

    platform = await get_platform_by_name(
        name,
    )

    if platform:
        await message.answer(
            "❌ Bunday platforma allaqachon mavjud."
        )
        return

    await state.update_data(
        name=name,
    )

    await state.set_state(
        PlatformState.waiting_icon,
    )

    await message.answer(
        "😀 Platforma emojisini yuboring.\n\n"
        "Masalan:\n"
        "📱\n"
        "📷\n"
        "🎵"
    )


@router.message(
    PlatformState.waiting_icon,
)
async def platform_icon(
    message: Message,
    state: FSMContext,
):
    data = await state.get_data()

    await create_platform(
        name=data["name"],
        icon=message.text.strip(),
    )

    await state.clear()

    await message.answer(
        "✅ Platforma muvaffaqiyatli qo'shildi.",
        reply_markup=smm_admin_menu(),
    )
