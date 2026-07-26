from aiogram import Router, F
from aiogram.types import Message
from sqlalchemy import select, func

from database.database import SessionLocal
from database.models.user import User
from database.models.order import Order

from keyboards.inline.profile import profile_keyboard
from utils.datetime import uzbek_time


router = Router()


@router.message(F.text == "👤 Mening hisobim")
async def profile_handler(message: Message):

    async with SessionLocal() as session:

        user_result = await session.execute(
            select(User).where(
                User.telegram_id == message.from_user.id
            )
        )

        user = user_result.scalar_one_or_none()

        if not user:
            await message.answer(
                "❌ Foydalanuvchi topilmadi."
            )
            return

        total_orders = await session.scalar(
            select(func.count(Order.id))
            .where(
                Order.telegram_id == user.telegram_id
            )
        )

        completed_orders = await session.scalar(
            select(func.count(Order.id))
            .where(
                Order.telegram_id == user.telegram_id,
                Order.status == "Completed",
            )
        )

        processing_orders = await session.scalar(
            select(func.count(Order.id))
            .where(
                Order.telegram_id == user.telegram_id,
                Order.status.in_(
                    [
                        "Pending",
                        "Processing",
                        "Partial",
                    ]
                ),
            )
        )

        cancelled_orders = await session.scalar(
            select(func.count(Order.id))
            .where(
                Order.telegram_id == user.telegram_id,
                Order.status == "Cancelled",
            )
        )

    premium = (
        "👑 Faol"
        if user.is_premium
        else "⚪ Oddiy"
    )

    username = (
        f"@{user.username}"
        if user.username
        else "Mavjud emas"
    )

    wallet = (
        user.wallet_id
        if user.wallet_id
        else "Mavjud emas"
    )

    full_name = (
        user.full_name.strip()
        if user.full_name
        else message.from_user.full_name
    )

    language = (
        "🇺🇿 O'zbek"
        if user.language == "uz"
        else "🇷🇺 Русский"
    )

    birthday = (
        user.birth_date.strftime("%d.%m.%Y")
        if user.birth_date
        else "Kiritilmagan"
    )

    registered = uzbek_time(
        user.created_at
    ).strftime(
        "%d.%m.%Y • %H:%M"
    )
    text = (
        "✨ <b>CHAT SEEN BOT ⚡️</b>\n"
        "━━━━━━━━━━━━━━━━━━\n\n"

        "👤 <b>Shaxsiy profil</b>\n\n"

        f"Xush kelibsiz, <b>{full_name}</b>!\n\n"

        "Hisobingiz va faoliyatingiz haqidagi\n"
        "asosiy ma'lumotlar quyida keltirilgan.\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "🆔 <b>Telegram ID:</b>\n"
        f"<code>{user.telegram_id}</code>\n\n"

        "📛 <b>Username:</b>\n"
        f"{username}\n\n"

        "💳 <b>Hisob ID:</b>\n"
        f"<code>{wallet}</code>\n\n"

        "💰 <b>Balans:</b>\n"
        f"<b>{user.balance:,} so'm</b>\n\n"

        "👑 <b>Tarif:</b>\n"
        f"{'🌟 Premium' if user.is_premium else '📦 Standard'}\n\n"

        "🌐 <b>Til:</b>\n"
        f"{language}\n\n"

        "🎂 <b>Tug'ilgan sana:</b>\n"
        f"{birthday}\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "📊 <b>Buyurtmalar statistikasi</b>\n\n"

        f"🛒 Jami: <b>{total_orders}</b>\n"
        f"✅ Tugallangan: <b>{completed_orders}</b>\n"
        f"🔄 Jarayonda: <b>{processing_orders}</b>\n"
        f"❌ Bekor qilingan: <b>{cancelled_orders}</b>\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "📅 <b>Ro'yxatdan o'tgan:</b>\n"
        f"{registered}\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "💙 <b>CHAT SEEN BOT ⚡️</b>\n"
        "<i>Professional SMM boshqaruv platformasi</i>\n\n"

        "━━━━━━━━━━━━━━━━━━\n\n"

        "👨‍💻 <b>Asoschi va loyiha rahbari</b>\n"
        "<b>Fozilbek Qurbonov</b>"
    )

    await message.answer(
        text,
        reply_markup=profile_keyboard(
            has_birth_date=user.birth_date is not None
        ),
    )
