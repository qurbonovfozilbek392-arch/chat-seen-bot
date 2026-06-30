from datetime import datetime
import random
import string

from sqlalchemy import select

from database.database import SessionLocal
from database.models.transaction import Transaction


def generate_transaction_id() -> str:
    date = datetime.now().strftime("%Y%m%d")
    random_code = "".join(
        random.choices(string.ascii_uppercase + string.digits, k=6)
    )
    return f"TRX-{date}-{random_code}"


async def create_transaction(
    sender_id: int | None,
    receiver_id: int | None,
    amount: int,
    transaction_type: str,
    description: str | None = None,
):
    async with SessionLocal() as session:
        transaction = Transaction(
            transaction_id=generate_transaction_id(),
            sender_id=sender_id,
            receiver_id=receiver_id,
            amount=amount,
            type=transaction_type,
            status="pending",
            description=description,
        )

        session.add(transaction)
        await session.commit()
        await session.refresh(transaction)

        return transaction


async def get_transaction(transaction_id: str):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Transaction).where(
                Transaction.transaction_id == transaction_id
            )
        )
        return result.scalar_one_or_none()


async def update_transaction_status(
    transaction_id: str,
    status: str,
):
    async with SessionLocal() as session:
        result = await session.execute(
            select(Transaction).where(
                Transaction.transaction_id == transaction_id
            )
        )

        transaction = result.scalar_one_or_none()

        if not transaction:
            return None

        transaction.status = status

        await session.commit()
        await session.refresh(transaction)

        return transaction
