from aiogram import Router, F
from aiogram.types import Message

from config import ADMINS
from keyboards.reply.wallet_settings_menu import (
    wallet_settings_menu,
)

from services.settings_service import (
    get_bool,
    get_int,
    get_setting,
)

from services.settings_service import set_setting

from aiogram.fsm.context import FSMContext

from states.settings import SettingsState

from aiogram.types import PhotoSize

router = Router()

@router.message(F.text == "💼 Wallet sozlamalari")
async def wallet_settings(message: Message):
    if message.from_user.id not in ADMINS:
        await message.answer(
            "❌ Siz admin emassiz."
        )
        return

    transfer = await get_bool("transfer_enabled")
    topup = await get_bool("wallet_topup_enabled")

    min_transfer = await get_int("min_transfer")
    min_topup = await get_int("min_topup")
    max_topup = await get_int("max_topup")

    card = await get_setting("card_number")
    note = await get_setting("payment_note")

    fee = await get_int("transfer_fee")
    cashback = await get_int("cashback_percent")

    qr = await get_setting("qr_file")

    text = (
        "💼 <b>Wallet sozlamalari</b>\n\n"

        f"🔄 Transfer: {'🟢 Yoqilgan' if transfer else '🔴 O‘chirilgan'}\n"
        f"💳 Hisob to'ldirish: {'🟢 Yoqilgan' if topup else '🔴 O‘chirilgan'}\n\n"

        f"💸 Minimal transfer: {min_transfer:,} so'm\n"
        f"💰 Minimal top-up: {min_topup:,} so'm\n"
        f"💰 Maksimal top-up: {max_topup:,} so'm\n\n"

        f"💳 Karta: {card or 'Kiritilmagan'}\n"
        f"📝 Izoh: {note or 'Kiritilmagan'}\n"
        f"📷 QR: {'Mavjud' if qr else 'Yuklanmagan'}\n\n"

        f"💸 Komissiya: {fee}%\n"
        f"🎁 Cashback: {cashback}%"
    )

    await message.answer(
        text,
        reply_markup=wallet_settings_menu(),
    )

@router.message(F.text == "🔄 Transfer")
async def toggle_transfer(message: Message):
    if message.from_user.id not in ADMINS:
        return

    enabled = await get_bool("transfer_enabled")

    await set_setting(
        "transfer_enabled",
        "false" if enabled else "true",
    )

    await wallet_settings(message)

@router.message(F.text == "💳 Hisob to'ldirish")
async def toggle_topup(message: Message):
    if message.from_user.id not in ADMINS:
        return

    enabled = await get_bool("wallet_topup_enabled")

    await set_setting(
        "wallet_topup_enabled",
        "false" if enabled else "true",
    )

    await wallet_settings(message)

@router.message(F.text == "💸 Minimal transfer")
async def change_min_transfer(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    current = await get_int("min_transfer")

    await state.set_state(
        SettingsState.change_min_transfer
    )

    await message.answer(
        "💸 Minimal transfer\n\n"
        f"Joriy qiymat: <b>{current:,}</b> so'm\n\n"
        "Yangi minimal transferni kiriting."
    )

@router.message(SettingsState.change_min_transfer)
async def save_min_transfer(
    message: Message,
    state: FSMContext,
):
    if not message.text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(message.text)

    if amount < 1000:
        await message.answer(
            "❌ Minimal qiymat 1 000 so'm."
        )
        return

    await set_setting(
        "min_transfer",
        str(amount),
    )

    await state.clear()

    await message.answer(
        "✅ Minimal transfer muvaffaqiyatli saqlandi."
    )

    await wallet_settings(message)

@router.message(F.text == "💰 Minimal top-up")
async def change_min_topup(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    current = await get_int("min_topup")

    await state.set_state(
        SettingsState.change_min_topup
    )

    await message.answer(
        "💰 Minimal top-up\n\n"
        f"Joriy qiymat: <b>{current:,}</b> so'm\n\n"
        "Yangi minimal top-up summasini kiriting."
    )

@router.message(SettingsState.change_min_topup)
async def save_min_topup(
    message: Message,
    state: FSMContext,
):
    if not message.text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(message.text)

    if amount < 1000:
        await message.answer(
            "❌ Minimal qiymat 1 000 so'm."
        )
        return

    await set_setting(
        "min_topup",
        str(amount),
    )

    await state.clear()

    await message.answer(
        "✅ Minimal top-up muvaffaqiyatli saqlandi."
    )

    await wallet_settings(message)

@router.message(F.text == "💰 Maksimal top-up")
async def change_max_topup(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    current = await get_int("max_topup")

    await state.set_state(
        SettingsState.change_max_topup
    )

    await message.answer(
        "💰 Maksimal top-up\n\n"
        f"Joriy qiymat: <b>{current:,}</b> so'm\n\n"
        "Yangi maksimal top-up summasini kiriting."
    )

@router.message(SettingsState.change_max_topup)
async def save_max_topup(
    message: Message,
    state: FSMContext,
):
    if not message.text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    amount = int(message.text)

    min_topup = await get_int("min_topup")

    if amount < min_topup:
        await message.answer(
            f"❌ Maksimal top-up {min_topup:,} so'mdan kam bo'lishi mumkin emas."
        )
        return

    await set_setting(
        "max_topup",
        str(amount),
    )

    await state.clear()

    await message.answer(
        "✅ Maksimal top-up muvaffaqiyatli saqlandi."
    )

    await wallet_settings(message)

@router.message(F.text == "💳 Karta raqami")
async def change_card_number(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    current = await get_setting("card_number")

    await state.set_state(
        SettingsState.change_card_number
    )

    await message.answer(
        "💳 Karta raqami\n\n"
        f"Joriy: <b>{current or 'Kiritilmagan'}</b>\n\n"
        "Yangi karta raqamini kiriting."
    )

@router.message(SettingsState.change_card_number)
async def save_card_number(
    message: Message,
    state: FSMContext,
):
    card = "".join(
        ch for ch in message.text
        if ch.isdigit()
    )

    if len(card) != 16:
        await message.answer(
            "❌ Karta raqami 16 xonali bo'lishi kerak."
        )
        return

    await set_setting(
        "card_number",
        card,
    )

    await state.clear()

    await message.answer(
        "✅ Karta raqami saqlandi."
    )

    await wallet_settings(message)

@router.message(F.text == "📝 To'lov izohi")
async def change_payment_note(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    current = await get_setting("payment_note")

    await state.set_state(
        SettingsState.change_payment_note
    )

    await message.answer(
        "📝 To'lov izohi\n\n"
        f"Joriy:\n<b>{current or 'Kiritilmagan'}</b>\n\n"
        "Yangi izohni yuboring."
    )

@router.message(SettingsState.change_payment_note)
async def save_payment_note(
    message: Message,
    state: FSMContext,
):
    note = message.text.strip()

    if len(note) < 3:
        await message.answer(
            "❌ Izoh juda qisqa."
        )
        return

    if len(note) > 500:
        await message.answer(
            "❌ Izoh 500 ta belgidan oshmasligi kerak."
        )
        return

    await set_setting(
        "payment_note",
        note,
    )

    await state.clear()

    await message.answer(
        "✅ To'lov izohi saqlandi."
    )

    await wallet_settings(message)

@router.message(F.text == "📷 QR kod")
async def upload_qr_start(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    await state.set_state(
        SettingsState.upload_qr
    )

    await message.answer(
        "📷 Yangi QR kod rasmini yuboring."
    )

@router.message(
    SettingsState.upload_qr,
    F.photo,
)
async def save_qr(
    message: Message,
    state: FSMContext,
):
    photo: PhotoSize = message.photo[-1]

    await set_setting(
        "qr_file",
        photo.file_id,
    )

    await state.clear()

    await message.answer(
        "✅ QR kod muvaffaqiyatli saqlandi."
    )

    await wallet_settings(message)

@router.message(SettingsState.upload_qr)
async def invalid_qr(
    message: Message,
    state: FSMContext,
):
    await message.answer(
        "❌ Iltimos, QR kod rasmini yuboring."
    )

@router.message(F.text == "💸 Komissiya")
async def change_transfer_fee(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    current = await get_int("transfer_fee")

    await state.set_state(
        SettingsState.change_transfer_fee
    )

    await message.answer(
        "💸 Transfer komissiyasi\n\n"
        f"Joriy: <b>{current}%</b>\n\n"
        "Yangi komissiyani kiriting (0-100)."
    )

@router.message(SettingsState.change_transfer_fee)
async def save_transfer_fee(
    message: Message,
    state: FSMContext,
):
    if not message.text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    fee = int(message.text)

    if fee < 0 or fee > 100:
        await message.answer(
            "❌ Komissiya 0-100 oralig'ida bo'lishi kerak."
        )
        return

    await set_setting(
        "transfer_fee",
        str(fee),
    )

    await state.clear()

    await message.answer(
        "✅ Komissiya saqlandi."
    )

    await wallet_settings(message)

@router.message(F.text == "🎁 Cashback")
async def change_cashback(
    message: Message,
    state: FSMContext,
):
    if message.from_user.id not in ADMINS:
        return

    current = await get_int("cashback_percent")

    await state.set_state(
        SettingsState.change_cashback
    )

    await message.answer(
        "🎁 Cashback\n\n"
        f"Joriy: <b>{current}%</b>\n\n"
        "Yangi cashback foizini kiriting (0-100)."
    )

@router.message(SettingsState.change_cashback)
async def save_cashback(
    message: Message,
    state: FSMContext,
):
    if not message.text.isdigit():
        await message.answer(
            "❌ Faqat raqam kiriting."
        )
        return

    cashback = int(message.text)

    if cashback < 0 or cashback > 100:
        await message.answer(
            "❌ Cashback 0-100 oralig'ida bo'lishi kerak."
        )
        return

    await set_setting(
        "cashback_percent",
        str(cashback),
    )

    await state.clear()

    await message.answer(
        "✅ Cashback saqlandi."
    )

    await wallet_settings(message)
