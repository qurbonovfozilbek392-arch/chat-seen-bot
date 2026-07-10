from sqlalchemy import select

from database.database import SessionLocal
from database.models.required_channel import RequiredChannel


async def get_channels():
    async with SessionLocal() as session:
        result = await session.execute(
            select(RequiredChannel)
            .where(RequiredChannel.is_active == True)
            .order_by(RequiredChannel.id)
        )
        return result.scalars().all()


async def add_channel(
    chat_id: int,
    username: str,
    title: str,
):
    async with SessionLocal() as session:
        channel = RequiredChannel(
            chat_id=chat_id,
            username=username,
            title=title,
        )

        session.add(channel)
        await session.commit()

        return channel


async def delete_channel(chat_id: int):
    async with SessionLocal() as session:
        channel = await session.scalar(
            select(RequiredChannel).where(
                RequiredChannel.chat_id == chat_id
            )
        )

        if not channel:
            return False

        await session.delete(channel)
        await session.commit()

        return True

async def channel_exists(
    chat_id: int,
    username: str,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(RequiredChannel).where(
                (RequiredChannel.chat_id == chat_id)
                | (RequiredChannel.username == username)
            )
        )

        return result.scalar_one_or_none()
