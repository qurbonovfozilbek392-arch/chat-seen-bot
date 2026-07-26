import uuid

from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User
from database.models.transaction import Transaction


def generate_transaction_id() -> str:
    return (
        "TRX"
        + uuid.uuid4().hex.upper()[:12]
    )


async def create_transaction(
    session,
    sender_id: int | None,
    receiver_id: int | None,
    amount: int,
    transaction_type: str,
    description: str | None = None,
    status: str = "success",
):
    trx = Transaction(
        transaction_id=generate_transaction_id(),
        sender_id=sender_id,
        receiver_id=receiver_id,
        amount=amount,
        type=transaction_type,
        status=status,
        description=description,
    )

    session.add(trx)
    await session.flush()

    return trx

async def admin_add_balance(
    wallet_id: str,
    amount: int,
):
    async with SessionLocal() as session:

        user = await session.scalar(
            select(User).where(
                User.wallet_id == wallet_id
            )
        )

        if user is None:
            return False, "Wallet topilmadi."

        user.balance += amount

        trx = await create_transaction(
            session=session,
            sender_id=None,
            receiver_id=user.id,
            amount=amount,
            transaction_type="admin_add",
            description="Admin balans qo'shdi",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "wallet_id": user.wallet_id,
            "full_name": user.full_name,
            "balance": user.balance,
        }

async def admin_remove_balance(
    wallet_id: str,
    amount: int,
):
    async with SessionLocal() as session:

        user = await session.scalar(
            select(User).where(
                User.wallet_id == wallet_id
            )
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
            transaction_type="admin_remove",
            description="Admin balans ayirdi",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "wallet_id": user.wallet_id,
            "full_name": user.full_name,
            "balance": user.balance,
        }

async def admin_set_balance(
    wallet_id: str,
    amount: int,
):
    async with SessionLocal() as session:

        user = await session.scalar(
            select(User).where(
                User.wallet_id == wallet_id
            )
        )

        if user is None:
            return False, "Wallet topilmadi."

        old_balance = user.balance
        difference = abs(amount - old_balance)

        user.balance = amount

        trx = await create_transaction(
            session=session,
            sender_id=None,
            receiver_id=user.id,
            amount=difference,
            transaction_type="admin_set",
            description=(
                f"Admin balansni o'rnatdi "
                f"({old_balance} -> {amount})"
            ),
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "wallet_id": user.wallet_id,
            "full_name": user.full_name,
            "balance": user.balance,
        }

async def transfer_balance(
    sender_telegram_id: int,
    receiver_wallet_id: str,
    amount: int,
):
    async with SessionLocal() as session:

        sender = await session.scalar(
            select(User).where(
                User.telegram_id == sender_telegram_id
            )
        )

        if sender is None:
            return False, "Yuboruvchi topilmadi."

        receiver = await session.scalar(
            select(User).where(
                User.wallet_id == receiver_wallet_id
            )
        )

        if receiver is None:
            return False, "Wallet topilmadi."

        if sender.id == receiver.id:
            return False, "O'zingizga pul yubora olmaysiz."

        if sender.wallet_status != "active":
            return False, "Sizning wallet bloklangan."

        if receiver.wallet_status != "active":
            return False, "Qabul qiluvchining walleti bloklangan."

        if sender.balance < amount:
            return False, "Balans yetarli emas."

        sender.balance -= amount
        receiver.balance += amount

        trx = await create_transaction(
            session=session,
            sender_id=sender.id,
            receiver_id=receiver.id,
            amount=amount,
            transaction_type="transfer",
            description="Wallet transfer",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "sender_balance": sender.balance,
            "receiver_balance": receiver.balance,
            "receiver_telegram_id": receiver.telegram_id,
        }

async def admin_confirm_topup(
    telegram_id: int,
    amount: int,
):
    async with SessionLocal() as session:

        user = await session.scalar(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        if user is None:
            return False, "Foydalanuvchi topilmadi."

        user.balance += amount

        trx = await create_transaction(
            session=session,
            sender_id=None,
            receiver_id=user.id,
            amount=amount,
            transaction_type="topup",
            description="Hisob to'ldirish",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "balance": user.balance,
            "full_name": user.full_name,
        }

async def pay_for_order(
    telegram_id: int,
    amount: int,
):
    async with SessionLocal() as session:

        user = await session.scalar(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        if user is None:
            return False, "Foydalanuvchi topilmadi."

        if user.wallet_status != "active":
            return False, "Wallet faol emas."

        if amount <= 0:
            return False, "Noto'g'ri summa."

        if user.balance < amount:
            return False, "Balansingizda mablag' yetarli emas."

        user.balance -= amount

        trx = await create_transaction(
            session=session,
            sender_id=user.id,
            receiver_id=None,
            amount=amount,
            transaction_type="order",
            description="SMM xizmat uchun to'lov",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "wallet_id": user.wallet_id,
            "balance": user.balance,
            "amount": amount,
        }

async def refund_order_payment(
    telegram_id: int,
    amount: int,
):
    async with SessionLocal() as session:

        user = await session.scalar(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        if user is None:
            return False, "Foydalanuvchi topilmadi."

        if amount <= 0:
            return False, "Noto'g'ri summa."

        user.balance += amount

        trx = await create_transaction(
            session=session,
            sender_id=None,
            receiver_id=user.id,
            amount=amount,
            transaction_type="order_refund",
            description="Buyurtma amalga oshmagani uchun mablag' qaytarildi",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "wallet_id": user.wallet_id,
            "balance": user.balance,
            "amount": amount,
        }

from sqlalchemy import func


async def get_user_transactions_count(user_id: int):
    async with SessionLocal() as session:
        count = await session.scalar(
            select(func.count())
            .select_from(Transaction)
            .where(
                (Transaction.sender_id == user_id)
                | (Transaction.receiver_id == user_id)
            )
        )

        return count or 0
