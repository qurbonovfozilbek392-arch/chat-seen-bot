from sqlalchemy import select

from database.database import SessionLocal
from database.models.service import Service


async def get_categories_by_platform(
    platform_name: str,
):
    async with SessionLocal() as session:

        result = await session.execute(
            select(Service.category)
            .distinct()
            .order_by(Service.category)
        )

        categories = result.scalars().all()

        platform = platform_name.lower()

        filtered = []

        for category in categories:
            text = category.lower()

            if platform in text:
                filtered.append(category)

        if platform == "telegram":
            filtered = [
                category
                for category in filtered
                if "⭐ stars" not in category.lower()
                and "[gift]" not in category.lower()
                and "premium" not in category.lower()
            ]

        return filtered
