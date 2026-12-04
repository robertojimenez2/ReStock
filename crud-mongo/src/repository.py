from typing import Any

from pymongo import ReturnDocument
from pymongo.errors import DuplicateKeyError

from database import (
    get_collection,
    parse_object_id,
    serialize_material,
    utc_now,
)
from models import MaterialCreate, MaterialUpdate


class MaterialNotFoundError(Exception):
    def __init__(self, material_id: str) -> None:
        super().__init__(f"Material {material_id} no encontrado")
        self.material_id = material_id


class MaterialAlreadyExistsError(Exception):
    def __init__(self, name: str) -> None:
        super().__init__(f"El material '{name}' ya existe")
        self.name = name


async def list_materials(
    *,
    category: str | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[dict[str, Any]]:
    query: dict[str, Any] = {}
    if category:
        query["category"] = category

    cursor = (
        get_collection()
        .find(query)
        .sort("name", 1)
        .skip(skip)
        .limit(limit)
    )
    return [serialize_material(document) async for document in cursor]


async def get_material(material_id: str) -> dict[str, Any] | None:
    object_id = parse_object_id(material_id)
    if object_id is None:
        return None

    document = await get_collection().find_one({"_id": object_id})
    return serialize_material(document) if document else None


async def create_material(data: MaterialCreate) -> dict[str, Any]:
    now = utc_now()
    document = {
        "name": data.name,
        "category": data.category,
        "description": data.description,
        "status": data.status.value,
        "created_at": now,
        "updated_at": now,
    }

    try:
        result = await get_collection().insert_one(document)
    except DuplicateKeyError as error:
        raise MaterialAlreadyExistsError(data.name) from error

    document["_id"] = result.inserted_id
    return serialize_material(document)


async def update_material(
    material_id: str,
    data: MaterialUpdate,
) -> dict[str, Any] | None:
    object_id = parse_object_id(material_id)
    if object_id is None:
        return None

    changes = data.model_dump(exclude_none=True)
    if not changes:
        return await get_material(material_id)

    status = changes.get("status")
    if status is not None:
        changes["status"] = status.value
    changes["updated_at"] = utc_now()

    try:
        document = await get_collection().find_one_and_update(
            {"_id": object_id},
            {"$set": changes},
            return_document=ReturnDocument.AFTER,
        )
    except DuplicateKeyError as error:
        raise MaterialAlreadyExistsError(changes.get("name", "")) from error

    return serialize_material(document) if document else None


async def delete_material(material_id: str) -> bool:
    object_id = parse_object_id(material_id)
    if object_id is None:
        return False

    result = await get_collection().delete_one({"_id": object_id})
    return result.deleted_count == 1
