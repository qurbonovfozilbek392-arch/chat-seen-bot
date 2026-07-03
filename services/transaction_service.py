from uuid import uuid4

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User
from database.models.transaction import Transaction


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
