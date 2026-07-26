from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

from services.platform_service import get_platform
from services.category_service import get_categories_by_platform
from services.service_service import get_services_by_category_name

from keyboards.inline.user_services import (
    user_services_keyboard,
)

router = Router()


@router.callback_query(
    F.data.startswith("user_category:")
)
async def category_selected(
    callback: CallbackQuery,
    state: FSMContext,
):
    data = callback.data.split(":")

    platform_id = int(data[1])
    index = int(data[2])

    platform = await get_platform(
        platform_id,
    )

    if not platform:
        await callback.answer(
            "Platforma topilmadi.",
            show_alert=True,
        )
        return

    categories = await get_categories_by_platform(
        platform.name,
    )

    if index >= len(categories):
        await callback.answer(
            "Kategoriya topilmadi.",
            show_alert=True,
        )
        return

    category = categories[index]

    services = await get_services_by_category_name(
        category,
    )

    if not services:
        await callback.answer(
            "Xizmatlar topilmadi.",
            show_alert=True,
        )
        return

    text = (
        f"📂 <b>{category}</b>\n\n"
        f"📦 Xizmatlar soni: <b>{len(services)}</b>\n\n"
    )

    for service in services[:50]:
        text += (
            f"🆔 {service.service_id} | "
            f"{service.name}\n"
        )

    if len(services) > 50:
        text += (
            f"\n... yana {len(services)-50} ta xizmat bor."
        )

    await state.update_data(
        platform_id=platform_id,
        category_index=index,
    )

    await callback.message.edit_text(
        text,
        reply_markup=user_services_keyboard(
            platform_id,
            index,
            services,
        ),
    )

    await callback.answer()
