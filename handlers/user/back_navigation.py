from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.platform_service import (
    get_platforms,
    get_platform,
)

from services.category_service import (
    get_categories_by_platform,
)

from services.service_service import (
    get_services_by_category_name,
)

from keyboards.inline.platforms import (
    platforms_keyboard,
)

from keyboards.inline.categories import (
    categories_keyboard,
)

from keyboards.inline.user_services import (
    user_services_keyboard,
)

router = Router()


@router.callback_query(
    F.data == "user_platforms"
)
async def back_platforms(
    callback: CallbackQuery,
):
    platforms = await get_platforms()

    await callback.message.edit_text(
        "<b>📱 Platformani tanlang</b>",
        reply_markup=platforms_keyboard(platforms),
    )

    await callback.answer()


@router.callback_query(
    F.data.startswith("user_back_categories:")
)
async def back_categories(
    callback: CallbackQuery,
):
    platform_id = int(
        callback.data.split(":")[1]
    )

    platform = await get_platform(
        platform_id,
    )

    categories = await get_categories_by_platform(
        platform.name,
    )

    await callback.message.edit_text(
        f"📂 <b>{platform.name}</b>\n\n"
        "Kategoriyani tanlang.",
        reply_markup=categories_keyboard(
            platform_id,
            categories,
        ),
    )

    await callback.answer()


@router.callback_query(
    F.data.startswith("user_back_services:")
)
async def back_services(
    callback: CallbackQuery,
):
    data = callback.data.split(":")

    platform_id = int(data[1])
    category_index = int(data[2])

    platform = await get_platform(
        platform_id,
    )

    categories = await get_categories_by_platform(
        platform.name,
    )

    category = categories[category_index]

    services = await get_services_by_category_name(
        category,
    )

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

    await callback.message.edit_text(
        text,
        reply_markup=user_services_keyboard(
            platform_id,
            category_index,
            services,
        ),
    )

    await callback.answer()
