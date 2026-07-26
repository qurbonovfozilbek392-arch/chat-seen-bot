from aiogram import Router, F
from aiogram.types import CallbackQuery

router = Router()


@router.callback_query(F.data == "close")
async def close_message(callback: CallbackQuery):
    try:
        await callback.message.delete()
    except Exception:
        pass

    await callback.answer()
