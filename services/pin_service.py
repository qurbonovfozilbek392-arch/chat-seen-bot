from datetime import datetime, timedelta

from database.models.user import User
from utils.security import verify_pin


def check_pin(user: User, pin: str):
    """
    Natija:
    (success, message)

    success=True  -> PIN to'g'ri
    success=False -> Xatolik yoki bloklangan
    """

    now = datetime.now()

    if user.blocked_until and user.blocked_until <= now:
        user.blocked_until = None
        user.wallet_status = "active"
        user.pin_attempts = 0

    if user.blocked_until and user.blocked_until > now:
        minutes = int((user.blocked_until - now).total_seconds() // 60) + 1
        return False, (
            f"🔒 Wallet vaqtincha bloklangan.\n"
            f"{minutes} daqiqadan keyin qayta urinib ko'ring."
        )

    if not verify_pin(pin, user.pin_hash):
        user.pin_attempts += 1

        if user.pin_attempts >= 3:
            user.wallet_status = "blocked"
            user.blocked_until = now + timedelta(minutes=5)
            user.pin_attempts = 0

            return False, (
                "🔒 Wallet 5 daqiqaga bloklandi.\n"
                "3 marta noto'g'ri PIN kiritildi."
            )

        return False, (
            f"❌ PIN noto'g'ri.\n"
            f"Qolgan urinishlar: {3 - user.pin_attempts}"
        )

    user.pin_attempts = 0

    return True, "OK"
