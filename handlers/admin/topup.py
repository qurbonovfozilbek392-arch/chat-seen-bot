from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.topup_service import (
    confirm_topup_request,
    reject_topup_request,
)

router = Router()


@router.callback_query(F.data.startswith("topup_accept:"))
async def confirm_topup(callback: CallbackQuery):
    request_id = int(
        callback.data.split(":")[1]
    )

    success, result = await confirm_topup_request(
        request_id=request_id,
        admin_id=callback.from_user.id,
    )

    if not success:
        await callback.answer(
            result,
            show_alert=True,
        )
        return

    await callback.bot.send_message(
        chat_id=result["telegram_id"],
        text=(
            "🎉 Hisobingiz muvaffaqiyatli to'ldirildi!\n\n"
            f"💰 Summa: {result['amount']:,} so'm\n"
            f"💳 Yangi balans: {result['balance']:,} so'm\n"
            f"🧾 Tranzaksiya: {result['transaction_id']}"
        ),
    )

    await callback.message.edit_caption(
        (callback.message.caption or "")
        + "\n\n✅ TASDIQLANDI"
    )

    await callback.answer(
        "✅ Hisob to'ldirildi."
    )


@router.callback_query(F.data.startswith("topup_reject:"))
async def reject_topup(callback: CallbackQuery):
    request_id = int(
        callback.data.split(":")[1]
    )

    success, result = await reject_topup_request(
        request_id=request_id,
        admin_id=callback.from_user.id,
    )

    if not success:
        await callback.answer(
            result,
            show_alert=True,
        )
        return

    await callback.bot.send_message(
        chat_id=result["telegram_id"],
        text=(
            "❌ Hisobni to'ldirish so'rovingiz rad etildi.\n\n"
            "Agar bu xato deb hisoblasangiz, administrator bilan bog'laning."
        ),
    )

    await callback.message.edit_caption(
        (callback.message.caption or "")
        + "\n\n❌ RAD ETILDI"
    )

    await callback.answer(
        "❌ So'rov rad etildi."
    )
