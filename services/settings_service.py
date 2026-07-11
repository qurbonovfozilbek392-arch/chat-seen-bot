from sqlalchemy import select

from database.database import SessionLocal
from database.models.system_setting import SystemSetting

DEFAULT_SETTINGS = {
    "transfer_enabled": "true",
    "wallet_topup_enabled": "true",

    "min_transfer": "1000",

    "min_topup": "1000",

    "transfer_fee": "0",
    "cashback_percent": "0",
    "referral_bonus": "2000",

    "card_number": "",
    "payment_note": "",
    "qr_file": "",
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
                        value=value,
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
            setting = SystemSetting(
                key=key,
                value=value,
            )
            session.add(setting)
        else:
            setting.value = value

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


async def get_bool(
    key: str,
    default: bool = False,
):
    value = await get_setting(
        key,
        "true" if default else "false",
    )

    return (
        str(value).lower()
        in (
            "true",
            "1",
            "yes",
            "on",
        )
    )
