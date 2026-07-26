from sqlalchemy import delete

from database.database import SessionLocal
from database.models.service import Service

from services.api_service import get_api
from services.api_client import ApiClient


async def sync_api_services(api_id: int):
    api = await get_api(api_id)

    if not api:
        raise Exception("API topilmadi")

    client = ApiClient(
        api.api_url,
        api.api_key,
    )

    services = await client.get_services()

    async with SessionLocal() as session:

        await session.execute(
            delete(Service).where(
                Service.api_id == api_id
            )
        )

        for item in services:

            session.add(
                Service(
                    api_id=api_id,
                    service_id=int(item.get("service", 0)),
                    name=item.get("name", ""),
                    category=item.get("category", ""),
                    type=item.get("type", "Default"),
                    rate=float(item.get("rate", 0)),
                    min_order=int(item.get("min", 0)),
                    max_order=int(item.get("max", 0)),
                    dripfeed=str(item.get("dripfeed", "0")).lower() in (
                        "1",
                        "true",
                        "yes",
                    ),
                    refill=str(item.get("refill", "0")).lower() in (
                        "1",
                        "true",
                        "yes",
                    ),
                    cancel=str(item.get("cancel", "0")).lower() in (
                        "1",
                        "true",
                        "yes",
                    ),
                    is_active=True,
                )
            )

        await session.commit()

    return len(services)
