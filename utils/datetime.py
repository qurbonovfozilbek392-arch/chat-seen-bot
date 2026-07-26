from datetime import datetime
from zoneinfo import ZoneInfo


UZBEKISTAN_TZ = ZoneInfo("Asia/Tashkent")


def uzbek_now() -> datetime:
    return datetime.now(UZBEKISTAN_TZ)


def uzbek_time(dt: datetime) -> datetime:
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo("UTC"))

    return dt.astimezone(UZBEKISTAN_TZ)
