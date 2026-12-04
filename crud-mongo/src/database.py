from datetime import UTC, datetime
from typing import Any

from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection

from config import settings

client: AsyncIOMotorClient = AsyncIOMotorClient(settings.mongo_url)
database = client[settings.mongo_db]


def get_collection() -> AsyncIOMotorCollection:
    return database[settings.mongo_collection]


async def init_indexes() -> None:
    collection = get_collection()
    await collection.create_index("name", unique=True)
    await collection.create_index("category")


def utc_now() -> datetime:
    return datetime.now(UTC)


def parse_object_id(value: str) -> ObjectId | None:
    if not ObjectId.is_valid(value):
        return None
    return ObjectId(value)


def serialize_material(document: dict[str, Any]) -> dict[str, Any]:
    material = {**document}
    material["id"] = str(material.pop("_id"))
    for field in ("created_at", "updated_at"):
        value = material.get(field)
        if isinstance(value, datetime):
            if value.tzinfo is None:
                value = value.replace(tzinfo=UTC)
            material[field] = value.astimezone(UTC).isoformat()
    return material
