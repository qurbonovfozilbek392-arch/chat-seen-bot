from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from services.settings_service import (
    get_bool,
    get_int,
    get_setting,
)

from services.topup_service import create_topup_request

from states.topup import TopUpState

from config import ADMINS
from keyboards.inline.topup_admin import topup_admin_keyboard

router = Router()

@router.message(F.text == "💰 Hisobni to'ldirish")
async def topup_start(
    message: Message,
    state: FSMContext,
):
    enabled = await get_bool("wallet_topup_enabled")

    if not enabled:
        await message.answer(
            "❌ Hisobni to'ldirish vaqtincha o'chirilgan."
        )
        return

    await state.clear()

    await state.set_state(
        TopUpState.enter_amount
    )

    min_topup = await get_int("min_topup")
    max_topup = await get_int("max_topup")

    text = (
        "💰 <b>Hisobni to'ldirish</b>\n\n"
        f"📉 Minimal: <b>{min_topup:,}</b> so'm\n"
    )

    if max_topup > 0:
        text += (
            f"📈 Maksimal: <b>{max_topup:,}</b> so'm\n\n"
        )
    else:
        text += "📈 Maksimal: <b>Cheklanmagan</b>\n\n"

    text += "💵 To'ldirmoqchi bo'lgan summani kiriting."

    await message.answer(text)

@router.message(F.text == "💰 Hisobni to'ldirish")
async def topup_start(
    message: Message,
    state: FSMContext,
):
    enabled = await get_bool("wallet_topup_enabled")

    if not enabled:
        await message.answer(
            "❌ Hisobni to'ldirish vaqtincha o'chirilgan."
        )
        return

    await state.clear()

    await state.set_state(
        TopUpState.enter_amount
    )

    min_topup = await get_int("min_topup")
    max_topup = await get_int("max_topup")

    text = (
        "💰 <b>Hisobni to'ldirish</b>\n\n"
        f"📉 Minimal: <b>{min_topup:,}</b> so'm\n"
    )

    if max_topup > 0:
        text += (
            f"📈 Maksimal: <b>{max_topup:,}</b> so'm\n\n"
        )
    else:
        text += "📈 Maksimal: <b>Cheklanmagan</b>\n\n"

    text += "💵 To'ldirmoqchi bo'lgan summani kiriting."

    await message.answer(text)

@router.message(TopUpState.enter_amount)
async def enter_amount(
    message: Message,
    state: FSMContext,
):
    text = message.text.replace(" ", "").strip()

    if not text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(text)

    min_topup = await get_int("min_topup")
    max_topup = await get_int("max_topup")

    if amount < min_topup:
        await message.answer(
            f"❌ Minimal summa {min_topup:,} so'm."
        )
        return

    if max_topup > 0 and amount > max_topup:
        await message.answer(
            f"❌ Maksimal summa {max_topup:,} so'm."
        )
        return

    await state.update_data(
        amount=amount,
    )

    card = await get_setting("card_number")
    note = await get_setting("payment_note")
    qr = await get_setting("qr_file")

    text = (
        "💳 <b>To'lov rekvizitlari</b>\n\n"
        f"💰 Summa: <b>{amount:,}</b> so'm\n\n"
        f"💳 Karta:\n<code>{card or 'Kiritilmagan'}</code>\n\n"
        f"📝 Izoh:\n{note or 'Kiritilmagan'}\n\n"
        "📷 To'lov qilganingizdan so'ng chek rasmini yuboring."
    )

    await state.set_state(
        TopUpState.upload_receipt
    )

    if qr:
        await message.answer_photo(
            photo=qr,
            caption=text,
        )
    else:
        await message.answer(text)

@router.message(
    TopUpState.upload_receipt,
    F.photo,
)
async def upload_receipt(
    message: Message,
    state: FSMContext,
):
    data = await state.get_data()

    amount = data["amount"]
    photo = message.photo[-1].file_id

    success, request = await create_topup_request(
        telegram_id=message.from_user.id,
        amount=amount,
        receipt_file_id=photo,
    )

    if not success:
        await message.answer(request)
        return

    text = (
        "💰 <b>Yangi hisob to'ldirish</b>\n\n"
        f"📝 So'rov ID: <b>#{request.id}</b>\n"
        f"👤 Foydalanuvchi: {message.from_user.full_name}\n"
        f"🆔 Telegram ID: <code>{message.from_user.id}</code>\n"
        f"💵 Summa: <b>{amount:,} so'm</b>"
    )

    for admin in ADMINS:
        await message.bot.send_photo(
            chat_id=admin,
            photo=photo,
            caption=text,
            reply_markup=topup_admin_keyboard(request.id),
        )

    await state.clear()

    await message.answer(
        "✅ Chekingiz adminga yuborildi.\n\n"
        "Tasdiqlangandan so'ng balansingiz avtomatik to'ldiriladi."
    )
