from sqlalchemy import select

from database.database import SessionLocal
from database.models.user import User
from database.models.topup_request import TopUpRequest
from services.transaction_service import create_transaction

async def create_topup_request(
    telegram_id: int,
    amount: int,
    receipt_file_id: str,
):
    async with SessionLocal() as session:

        user = await session.scalar(
            select(User).where(
                User.telegram_id == telegram_id
            )
        )

        if user is None:
            return False, "Foydalanuvchi topilmadi."

        request = TopUpRequest(
            user_id=user.id,
            amount=amount,
            receipt_file_id=receipt_file_id,
        )

        session.add(request)

        await session.commit()
        await session.refresh(request)

        return True, request

from datetime import datetime


async def confirm_topup_request(
    request_id: int,
    admin_id: int,
):
    async with SessionLocal() as session:

        request = await session.get(
            TopUpRequest,
            request_id,
        )

        if request is None:
            return False, "So'rov topilmadi."

        if request.status != "pending":
            return False, "Bu so'rov allaqachon yakunlangan."

        user = await session.get(
            User,
            request.user_id,
        )

        if user is None:
            return False, "Foydalanuvchi topilmadi."

        user.balance += request.amount

        request.status = "accepted"
        request.confirmed_by = admin_id

        if hasattr(request, "confirmed_at"):
            request.confirmed_at = datetime.utcnow()

        trx = await create_transaction(
            session=session,
            sender_id=None,
            receiver_id=user.id,
            amount=request.amount,
            transaction_type="topup",
            description="Hisob to'ldirish",
        )

        await session.commit()

        return True, {
            "transaction_id": trx.transaction_id,
            "telegram_id": user.telegram_id,
            "balance": user.balance,
            "amount": request.amount,
        }

async def reject_topup_request(
    request_id: int,
    admin_id: int,
):
    async with SessionLocal() as session:

        request = await session.get(
            TopUpRequest,
            request_id,
        )

        if request is None:
            return False, "So'rov topilmadi."

        if request.status != "pending":
            return False, "Bu so'rov allaqachon yakunlangan."

        request.status = "rejected"
        request.confirmed_by = admin_id

        if hasattr(request, "confirmed_at"):
            request.confirmed_at = datetime.utcnow()

        await session.commit()

        user = await session.get(
            User,
            request.user_id,
        )

        return True, {
            "telegram_id": user.telegram_id,
            "amount": request.amount,
        }
