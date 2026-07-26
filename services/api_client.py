import asyncio
import logging
from typing import Any

import aiohttp


logger = logging.getLogger(__name__)


class ApiClient:
    """
    PerfectPanel / JustAnotherPanel API v2 Client
    """

    def __init__(
        self,
        api_url: str,
        api_key: str,
        timeout: int = 30,
    ):
        self.api_url = api_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

    async def _request(
        self,
        action: str,
        **params,
    ) -> dict[str, Any]:
        """
        API ga POST request yuboradi.
        """

        payload = {
            "key": self.api_key,
            "action": action,
            **params,
        }

        timeout = aiohttp.ClientTimeout(
            total=self.timeout,
        )

        last_error = None

        for attempt in range(3):
            try:
                async with aiohttp.ClientSession(
                    timeout=timeout,
                ) as session:

                    async with session.post(
                        self.api_url,
                        data=payload,
                        ssl=False,
                    ) as response:

                        if response.status != 200:
                            raise Exception(
                                f"HTTP {response.status}"
                            )

                        data = await response.json(
                            content_type=None,
                        )

                        print("REQUEST:", payload)
                        print("RESPONSE:", data)

                        return data

            except (
                asyncio.TimeoutError,
                aiohttp.ClientError,
                ConnectionAbortedError,
                OSError,
            ) as e:

                last_error = e
                logger.exception(e)

                if attempt < 2:
                    await asyncio.sleep(1)
                    continue

        raise Exception(
            f"API connection error: {last_error}"
        )

    async def get_balance(self) -> dict[str, Any]:
        """
        API balansini olish.
        """

        return await self._request(
            "balance",
        )

    async def get_services(self) -> list[dict[str, Any]]:
        """
        API xizmatlari ro'yxatini olish.
        """

        result = await self._request(
            "services",
        )

        if isinstance(result, list):
            return result

        if isinstance(result, dict):
            if "error" in result:
                raise Exception(result["error"])

        raise Exception(
            "Invalid services response"
        )

    async def get_service_by_id(
        self,
        service_id: int,
    ) -> dict | None:
        """
        API dan bitta xizmatni ID bo'yicha olish.
        """

        services = await self.get_services()

        for service in services:
            if int(service.get("service", 0)) == service_id:
                return service

        return None

    async def create_order(
        self,
        service: int,
        link: str,
        quantity: int,
    ) -> dict[str, Any]:
        """
        API ga yangi buyurtma yuborish.
        """

        result = await self._request(
            "add",
            service=service,
            link=link,
            quantity=quantity,
        )

        if isinstance(result, dict):
            if "error" in result:
                raise Exception(result["error"])

            return result

        raise Exception("Invalid add order response")

    async def get_order_status(
        self,
        order_id: int,
    ) -> dict[str, Any]:
        """
        Buyurtma holatini olish.
        """

        result = await self._request(
            "status",
            order=order_id,
        )

        if isinstance(result, dict):
            if "error" in result:
                raise Exception(result["error"])

            return result

        raise Exception("Invalid status response")


    async def get_orders(
        self,
    ) -> list[dict[str, Any]]:
        """
        API dagi barcha buyurtmalar.
        """

        result = await self._request("orders")

        if isinstance(result, list):
            return result

        if isinstance(result, dict):
            if "error" in result:
                raise Exception(result["error"])

        raise Exception("Invalid orders response")


    async def cancel_order(
        self,
        order_id: int,
    ) -> dict[str, Any]:
        """
        Buyurtmani bekor qilish.
        """

        result = await self._request(
            "cancel",
            order=order_id,
        )

        if isinstance(result, dict):
            if "error" in result:
                raise Exception(result["error"])

            return result

        raise Exception("Invalid cancel response")


    async def get_multiple_status(
        self,
        order_ids: list[int],
    ) -> dict[str, Any]:
        """
        Bir nechta buyurtma holatini olish.
        """

        result = await self._request(
            "status",
            orders=",".join(map(str, order_ids)),
        )

        if isinstance(result, dict):
            if "error" in result:
                raise Exception(result["error"])

            return result

        raise Exception("Invalid multiple status response")

from urllib.parse import urlparse


def extract_panel_name(
    api_url: str,
) -> str:
    host = urlparse(api_url).netloc.lower()

    if host.startswith("www."):
        host = host[4:]

    name = host.split(".")[0]

    if not name:
        return "Unknown"

    return name.capitalize()

async def test_connection(
    api_url: str,
    api_key: str,
):
    try:
        client = ApiClient(
            api_url=api_url,
            api_key=api_key,
        )

        balance = await client.get_balance()
        services = await client.get_services()

        return {
            "success": True,
            "name": extract_panel_name(api_url),
            "balance": float(
                balance.get("balance", 0)
            ),
            "currency": balance.get(
                "currency",
                "USD",
            ),
            "services_count": len(services),
            "error": None,
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
        }
