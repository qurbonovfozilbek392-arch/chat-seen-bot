from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.platform_service import get_platform
from services.category_service import get_categories_by_platform

from keyboards.inline.categories import categories_keyboard

router = Router()


@router.callback_query(
    F.data.startswith("platform:")
)
async def platform_selected(
    callback: CallbackQuery,
):
    platform_id = int(
        callback.data.split(":")[1]
    )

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

    if not categories:
        await callback.answer(
            "Bu platformada kategoriyalar mavjud emas.",
            show_alert=True,
        )
        return

    await callback.message.edit_text(
        f"{platform.icon} <b>{platform.name}</b>\n\n"
        "Kerakli kategoriyani tanlang.",
        reply_markup=categories_keyboard(
            platform.id,
            categories,
        ),
    )

    await callback.answer()
