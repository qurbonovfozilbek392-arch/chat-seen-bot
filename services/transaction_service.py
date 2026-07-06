from uuid import uuid4

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User
from database.models.transaction import Transaction

async def get_user_by_telegram(session, telegram_id: int):
    result = await session.execute(
        select(User).where(
            User.telegram_id == telegram_id
        )
    )

    return result.scalar_one_or_none()


async def get_user_by_wallet(session, wallet_id: str):
    result = await session.execute(
        select(User).where(
            User.wallet_id == wallet_id
        )
    )

    return result.scalar_one_or_none()


async def create_transaction(
    session,
    sender_id,
    receiver_id,
    amount,
    trx_type,
    description,
):
    trx = Transaction(
        transaction_id=uuid4().hex[:12].upper(),
        sender_id=sender_id,
        receiver_id=receiver_id,
        amount=amount,
        type=trx_type,
        status="success",
        description=description,
    )

    session.add(trx)

    return trx

async def admin_add_balance(
    wallet_id: str,
    amount: int,
):
    async with SessionLocal() as session:

        user = await get_user_by_wallet(
            session,
            wallet_id,
        )

        if user is None:
            return False, "Wallet topilmadi."

        user.balance += amount

        trx = await create_transaction(
            session=session,
            sender_id=None,
            receiver_id=user.id,
            amount=amount,
            trx_type="admin_add",
            description="Admin balance add",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "balance": user.balance,
            "full_name": user.full_name,
        }

async def admin_remove_balance(
    wallet_id: str,
    amount: int,
):
    async with SessionLocal() as session:

        user = await get_user_by_wallet(
            session,
            wallet_id,
        )

        if user is None:
            return False, "Wallet topilmadi."

        if user.balance < amount:
            return False, "Balans yetarli emas."

        user.balance -= amount

        trx = await create_transaction(
            session=session,
            sender_id=user.id,
            receiver_id=None,
            amount=amount,
            trx_type="admin_remove",
            description="Admin balance remove",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "balance": user.balance,
            "full_name": user.full_name,
        }

async def transfer_balance(
    sender_telegram_id: int,
    receiver_wallet_id: str,
    amount: int,
):
    async with SessionLocal() as session:

        sender_result = await session.execute(
            select(User).where(User.telegram_id == sender_telegram_id)
        )
        sender = sender_result.scalar_one_or_none()

        if sender is None:
            return False, "Sender topilmadi."

        receiver_result = await session.execute(
            select(User).where(User.wallet_id == receiver_wallet_id)
        )
        receiver = receiver_result.scalar_one_or_none()

        if receiver is None:
            return False, "Wallet topilmadi."

        if sender.id == receiver.id:
            return False, "O'zingizga yubora olmaysiz."

        if sender.balance < amount:
            return False, "Balans yetarli emas."

        sender.balance -= amount
        receiver.balance += amount

        trx = Transaction(
            transaction_id=uuid4().hex[:12].upper(),
            sender_id=sender.id,
            receiver_id=receiver.id,
            amount=amount,
            type="transfer",
            status="success",
            description="Wallet transfer",
        )

        session.add(trx)

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "receiver_telegram_id": receiver.telegram_id,
            "receiver_balance": receiver.balance,
        }
