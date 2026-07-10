from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.exceptions import TelegramBadRequest

from config import ADMINS

from keyboards.reply.admin_menu import admin_menu
from keyboards.reply.required_channel_menu import (
    required_channel_menu,
)
from keyboards.inline.required_channel import (
    confirm_required_channel_keyboard,
)

from keyboards.inline.required_channel_manage import (
    delete_channel_keyboard,
    confirm_delete_channel_keyboard,
)

from states.admin import RequiredChannelState

from services.required_channel_service import (
    add_channel,
    get_channels,
    delete_channel,
    channel_exists,
)

router = Router()


def is_admin(user_id: int) -> bool:
    return user_id in ADMINS


@router.message(F.text == "📡 Majburiy obuna")
async def required_channel_panel(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    await state.clear()

    await message.answer(
        "📡 <b>Majburiy obuna</b>\n\n"
        "Kerakli bo'limni tanlang.",
        reply_markup=required_channel_menu(),
    )


@router.message(F.text == "⬅️ Admin panel")
async def back_admin_panel(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    await state.clear()

    await message.answer(
        "🛠 Admin panel",
        reply_markup=admin_menu(),
    )


@router.message(F.text == "➕ Kanal qo'shish")
async def add_channel_start(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    await state.set_state(
        RequiredChannelState.add_channel
    )

    await message.answer(
        "📢 Kanal username sini yuboring.\n\n"
        "Masalan:\n"
        "<code>@chatseenuzz</code>\n\n"
        "⚠️ Avval botni kanalga administrator qiling."
    )

@router.message(RequiredChannelState.add_channel)
async def add_channel_save(
    message: Message,
    state: FSMContext,
):
    if not is_admin(message.from_user.id):
        return

    username = message.text.strip()

    if username.startswith("https://t.me/"):
        username = username.replace("https://t.me/", "")
    elif username.startswith("t.me/"):
        username = username.replace("t.me/", "")

    if username.startswith("@"):
        username = username[1:]

    if not username:
        await message.answer(
            "❌ Username kiriting.\n\n"
            "Masalan:\n"
            "<code>@chatseenuzz</code>"
        )
        return

    try:
        chat = await message.bot.get_chat(f"@{username}")
    except TelegramBadRequest:
        await message.answer(
            "❌ Kanal topilmadi.\n\n"
            "Username noto'g'ri yoki kanal mavjud emas."
        )
        return

    me = await message.bot.get_me()

    member = await message.bot.get_chat_member(
        chat.id,
        me.id,
    )

    if member.status not in (
        "administrator",
        "creator",
    ):
        await message.answer(
            "❌ Bot ushbu kanalga administrator qilinmagan.\n\n"
            "Botni kanalga administrator qilib, username ni qayta yuboring."
        )
        return

    await state.update_data(
        chat_id=chat.id,
        username=f"@{username}",
        title=chat.title,
    )

    await state.set_state(
        RequiredChannelState.confirm_add_channel
    )

    await message.answer(
        "✅ <b>Kanal topildi</b>\n\n"
        f"📢 {chat.title}\n"
        f"🆔 <code>{chat.id}</code>\n"
        f"🔗 @{username}\n\n"
        "Tasdiqlaysizmi?",
        reply_markup=confirm_required_channel_keyboard(),
    )

@router.callback_query(F.data == "confirm_required_channel")
async def confirm_required_channel(
    callback: CallbackQuery,
    state: FSMContext,
):
    if not is_admin(callback.from_user.id):
        await callback.answer()
        return

    data = await state.get_data()

    exists = await channel_exists(
        data["chat_id"],
        data["username"],
    )

    if exists:
        await state.clear()

        await callback.message.edit_text(
            "❌ Ushbu kanal allaqachon qo'shilgan."
        )

        await callback.answer()
        return

    await add_channel(
        chat_id=data["chat_id"],
        username=data["username"],
        title=data["title"],
    )

    await state.clear()

    await callback.message.edit_text(
        "✅ Kanal muvaffaqiyatli qo'shildi."
    )

    await callback.message.answer(
        "📡 Majburiy obuna menyusi",
        reply_markup=required_channel_menu(),
    )

    await callback.answer()


@router.callback_query(F.data == "cancel_required_channel")
async def cancel_required_channel(
    callback: CallbackQuery,
    state: FSMContext,
):
    if not is_admin(callback.from_user.id):
        await callback.answer()
        return

    await state.clear()

    await callback.message.edit_text(
        "❌ Kanal qo'shish bekor qilindi."
    )

    await callback.message.answer(
        "📡 Majburiy obuna menyusi",
        reply_markup=required_channel_menu(),
    )

    await callback.answer()

@router.message(F.text == "📋 Kanallar")
async def channels_list(
    message: Message,
):
    if not is_admin(message.from_user.id):
        return

    channels = await get_channels()

    if not channels:
        await message.answer(
            "📭 Hozircha majburiy obuna kanallari mavjud emas."
        )
        return

    text = "📡 <b>Majburiy obuna kanallari</b>\n\n"

    for i, channel in enumerate(channels, start=1):
        await message.answer(
            f"📡 <b>{i}. {channel.title}</b>\n\n"
            f"🆔 <code>{channel.chat_id}</code>\n"
            f"🔗 {channel.username}",
        reply_markup=delete_channel_keyboard(
            channel.chat_id
        ),
    )

@router.callback_query(F.data.startswith("delete_channel:"))
async def delete_channel_confirm(
    callback: CallbackQuery,
):
    if not is_admin(callback.from_user.id):
        await callback.answer()
        return

    chat_id = int(callback.data.split(":")[1])

    await callback.message.edit_reply_markup(
        reply_markup=confirm_delete_channel_keyboard(chat_id)
    )

    await callback.answer()


@router.callback_query(F.data.startswith("confirm_delete_channel:"))
async def confirm_delete_channel(
    callback: CallbackQuery,
):
    if not is_admin(callback.from_user.id):
        await callback.answer()
        return

    chat_id = int(callback.data.split(":")[1])

    success = await delete_channel(chat_id)

    if success:
        await callback.message.edit_text(
            "✅ Kanal muvaffaqiyatli o'chirildi."
        )
    else:
        await callback.message.edit_text(
            "❌ Kanal topilmadi."
        )

    await callback.answer()


@router.callback_query(F.data == "cancel_delete_channel")
async def cancel_delete_channel(
    callback: CallbackQuery,
):
    if not is_admin(callback.from_user.id):
        await callback.answer()
        return

    await callback.message.edit_reply_markup(reply_markup=None)

    await callback.answer("Bekor qilindi.")
