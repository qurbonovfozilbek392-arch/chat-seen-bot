import asyncio
import logging
from datetime import datetime, timedelta

from sqlalchemy import select

from database.database import SessionLocal
from database.models.system_setting import SystemSetting
from database.models.user import User

logger = logging.getLogger(__name__)


async def remove_expired_premium():
    """
    Premium muddati tugagan foydalanuvchilarni tekshiradi
    va Premium holatini bekor qiladi.
    """

    now = datetime.now()

    async with SessionLocal() as session:
        result = await session.execute(

    select(User).where(
        User.is_premium.is_(True),
        User.premium_until.is_not(None),
        User.premium_until <= now,
    )
)

        expired_users = result.scalars().all()

        if not expired_users:
            return

        for user in expired_users:
            user.is_premium = False
            user.premium_until = None

        await session.commit()

        logger.info(
            "👑 Premium muddati tugadi: %s ta foydalanuvchi",
            len(expired_users),
        )

async def process_birthdays(bot):
    """
    Bugun tug'ilgan kuni bo'lgan foydalanuvchilarni
    tabriklaydi va 3 kunlik Premium beradi.
    """

    now = datetime.now()

    async with SessionLocal() as session:
        result = await session.execute(select(User))
        users = result.scalars().all()

        for user in users:

            if user.birth_date is None:
                continue

            if (
                user.birth_date.day != now.day
                or user.birth_date.month != now.month
            ):
                continue

            if user.last_birthday_reward_year == now.year:
                continue

            user.is_premium = True
            user.premium_until = now + timedelta(days=3)
            user.last_birthday_reward_year = now.year

            await session.commit()

            logger.info(
                "🎂 Tug'ilgan kun sovg'asi berildi: %s",
                user.telegram_id,
            )

            try:
                await bot.send_message(
                    user.telegram_id,
                    "🎉 <b>Tug‘ilgan kuningiz muborak!</b> 🎂\n\n"
                    "Assalomu alaykum!\n\n"
                    "Bugungi quvonchli kun bilan Sizni chin qalbdan tabriklaymiz! 💐\n\n"
                    "Sizga sog‘liq, baxt, omad va barcha ezgu niyatlaringiz amalga oshishini tilaymiz.\n\n"
                    "──────────────\n"
                    "Hurmat bilan,\n"
                    "👨‍💻 <b>Fozil Qurbonov</b>\n"
                    "<i>Chat Seen Bot asoschisi</i> ⚡",
                )

                await asyncio.sleep(2)

                await bot.send_message(
                    user.telegram_id,
                    "🎁 <b>Chat Seen Bot sovg‘asi!</b> 👑\n\n"
                    "Tug‘ilgan kuningiz munosabati bilan hisobingizga "
                    "<b>3 kunlik Premium</b> avtomatik faollashtirildi.\n\n"
                    "Premium imkoniyatlaridan maroqli foydalaning!\n\n"
                    "Yana bir bor tug‘ilgan kuningiz muborak! 🎊",
                )

            except Exception as e:
                logger.error(
                    "Birthday xabari yuborilmadi (%s): %s",
                    user.telegram_id,
                    e,
                )

            await asyncio.sleep(0.2)

async def founder_birthday_event(bot):
    """
    Founder Birthday Event.
    Har yili 27-iyul kuni faqat bir marta ishlaydi.
    """

    now = datetime.now()

    if (
        now.month != 7
        or now.day != 27
        or now.hour != 9
        or now.minute != 0
        or not (0 <= now.second <= 10)
    ):
        return

    setting_key = f"founder_birthday_{now.year}"

    async with SessionLocal() as session:

        result = await session.execute(
            select(SystemSetting).where(
                SystemSetting.key == setting_key
            )
        )

        if result.scalar_one_or_none():
            return

        founder_message = (
            "🎉 <b>Bugun alohida kun!</b> 🎂\n\n"
            "Bugun Chat Seen Bot asoschisi — "
            "<b>Fozil Qurbonov</b>ning tavallud ayyomi.\n\n"
            "Chat Seen Bot rivojiga qo‘shayotgan mehnati uchun "
            "unga sog‘liq, baxt, omad va ulkan muvaffaqiyatlar tilaymiz. 💙\n\n"
            "🎈 Siz ham tabrik va ezgu tilaklaringizni "
            "rasmiy kanalimizda qoldirishingiz mumkin.\n\n"
            "📢 <a href='https://t.me/chatseenuzz'>@chatseenuzz</a>\n\n"
            "──────────────\n"
            "⚡ Chat Seen Bot Team"
        )

        users = (
            await session.execute(select(User))
        ).scalars().all()

        for user in users:
            try:
                await bot.send_message(
                    user.telegram_id,
                    founder_message,
                    disable_web_page_preview=True,
                )
                await asyncio.sleep(0.05)
            except Exception:
                pass

        try:
            await bot.send_message(
                "@chatseenuzz",
                founder_message,
                disable_web_page_preview=True,
            )
        except Exception:
            pass

        session.add(
            SystemSetting(
                key=setting_key,
                value="done",
            )
        )

        await session.commit()

        logger.info("🎂 Founder Birthday Event bajarildi.")

async def birthday_scheduler(bot):
    """
    Birthday scheduler.
    Har soniyada ishlaydi.
    """

    logger.info("🎂 Birthday Scheduler ishga tushdi.")

    while True:
        try:

            await remove_expired_premium()

            now = datetime.now()

            if (
                now.hour == 0
                and now.minute == 0
                and 0 <= now.second <= 10
            ):
                await process_birthdays(bot)

            await founder_birthday_event(bot)

        except Exception as e:
            logger.exception(
                "Birthday Scheduler xatosi: %s",
                e,
            )

        await asyncio.sleep(1)


