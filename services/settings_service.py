from sqlalchemy import select

from database.database import SessionLocal
from database.models.system_setting import SystemSetting


DEFAULT_SETTINGS = {
    # Wallet
    "transfer_enabled": "true",
    "wallet_topup_enabled": "true",

    "min_transfer": "1000",
    "min_topup": "1000",

    "transfer_fee": "0",
    "cashback_percent": "0",

    "card_number": "",
    "payment_note": "",
    "qr_file": "",

    # Maintenance
    "maintenance_mode": "false",
    "maintenance_title": "🛠 Texnik ishlar olib borilmoqda",
    "maintenance_text": (
        "Hozirda Chat Seen Bot ⚡️ da texnik ishlar olib borilmoqda.\n\n"
        "Iltimos, birozdan so'ng qayta urinib ko'ring."
    ),
    "maintenance_button": "🔄 Keyinroq urinib ko'ring",
}


async def create_default_settings():
    async with SessionLocal() as session:
        for key, value in DEFAULT_SETTINGS.items():
            setting = await session.scalar(
                select(SystemSetting).where(
                    SystemSetting.key == key
                )
            )

            if setting is None:
                session.add(
                    SystemSetting(
                        key=key,
                        value=str(value),
                    )
                )

        await session.commit()


async def get_setting(
    key: str,
    default: str | None = None,
):
    async with SessionLocal() as session:
        setting = await session.scalar(
            select(SystemSetting).where(
                SystemSetting.key == key
            )
        )

        if setting is None:
            return default

        return setting.value


async def set_setting(
    key: str,
    value: str,
):
    async with SessionLocal() as session:
        setting = await session.scalar(
            select(SystemSetting).where(
                SystemSetting.key == key
            )
        )

        if setting is None:
            session.add(
                SystemSetting(
                    key=key,
                    value=str(value),
                )
            )
        else:
            setting.value = str(value)

        await session.commit()


async def get_int(
    key: str,
    default: int = 0,
):
    value = await get_setting(
        key,
        str(default),
    )

    try:
        return int(value)
    except (TypeError, ValueError):
        return default


async def get_float(
    key: str,
    default: float = 0,
):
    value = await get_setting(
        key,
        str(default),
    )

    try:
        return float(value)
    except (TypeError, ValueError):
        return default


async def get_bool(
    key: str,
    default: bool = False,
):
    value = await get_setting(
        key,
        "true" if default else "false",
    )

    return str(value).lower() in (
        "true",
        "1",
        "yes",
        "on",
    )
