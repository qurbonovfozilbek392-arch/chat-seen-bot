from services.api_client import ApiClient
from services.api_service import get_api
from services.order_service import (
    get_order,
    update_order_progress,
)


async def refresh_order(order_id: int):
    order = await get_order(order_id)

    if not order:
        return None

    api = await get_api(order.api_id)

    if not api:
        return None

    client = ApiClient(
        api_url=api.api_url,
        api_key=api.api_key,
    )

    try:
        orders = await client.get_orders()

        print("ORDERS:", orders)

        api_order = None

        for item in orders:
            if str(item.get("order")) == str(order.api_order_id):
                api_order = item
                break

        if api_order is None:
            return None

        new_status = api_order.get("status", order.status)

        print(
            "FOUND ORDER:",
            order.api_order_id,
            new_status,
        )

        charge = api_order.get("charge", 0)

        start_count = 0
        remains = 0

        changed = (
            new_status != order.status
        )

        if changed:
            await update_order_progress(
                order.id,
                new_status,
                start_count,
                remains,
            )

            order.status = new_status

        return {
            "changed": changed,
            "new_status": new_status,
            "order": order,
            "charge": charge,
        }

    except Exception as e:
        import traceback

        print("=" * 60)
        print("ORDER REFRESH ERROR")
        traceback.print_exc()
        print("=" * 60)

        return None
