from sqlalchemy import select

from database.database import SessionLocal
from database.models.referral import Referral
from database.models.user import User
from aiogram import Bot

async def get_referral_by_referred(
    referred_id: int,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Referral).where(
                Referral.referred_id == referred_id
            )
        )

        return result.scalar_one_or_none()

async def get_user_by_telegram_id(
    telegram_id: int,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        return result.scalar_one_or_none()

async def create_referral(
    referrer_id: int,
    referred_id: int,
):
    async with SessionLocal() as session:
        referral = Referral(
            referrer_id=referrer_id,
            referred_id=referred_id,
        )

        session.add(referral)
        await session.commit()
        await session.refresh(referral)

        return referral

async def can_create_referral(
    referrer_telegram_id: int,
    referred_telegram_id: int,
):
    if referrer_telegram_id == referred_telegram_id:
        return False

    referrer = await get_user_by_telegram_id(
        referrer_telegram_id
    )

    if not referrer:
        return False

    referred = await get_user_by_telegram_id(
        referred_telegram_id
    )

    if not referred:
        return True

    exists = await get_referral_by_referred(
        referred.id
    )

    if exists:
        return False

    return True

async def process_referral(
    bot: Bot,
    referrer_telegram_id: int,
    referred_telegram_id: int,
):

    if not await can_create_referral(
        referrer_telegram_id,
        referred_telegram_id,
    ):
        return None

    referrer = await get_user_by_telegram_id(
        referrer_telegram_id
    )

    referred = await get_user_by_telegram_id(
        referred_telegram_id
    )

    if not referrer or not referred:
        return None

    referral = await create_referral(
        referrer_id=referrer.id,
        referred_id=referred.id,
    )

    await bot.send_message(
        chat_id=referrer.telegram_id,
        text=(
            "🎉 Sizning referal havolangiz orqali yangi foydalanuvchi botga kirdi.\n\n"
            f"👤 ID: <code>{referred.telegram_id}</code>\n\n"
            "⏳ U ro'yxatdan o'tishni yakunlagach, sizga referal bonusi beriladi."
        ),
    )

    return referral
