from enum import Enum
from typing import Any

import strawberry
from graphql import GraphQLError

from models import MaterialCreate as MaterialCreateModel
from models import MaterialStatus as MaterialStatusModel
from models import MaterialUpdate as MaterialUpdateModel
from repository import (
    MaterialAlreadyExistsError,
    create_material,
    delete_material,
    get_material,
    list_materials,
    update_material,
)


@strawberry.enum
class MaterialStatus(Enum):
    ACTIVE = "ACTIVE"
    PENDING = "PENDING"
    REJECTED = "REJECTED"


@strawberry.type
class Material:
    id: strawberry.ID
    name: str
    category: str
    description: str | None
    status: MaterialStatus
    created_at: str
    updated_at: str


@strawberry.input
class MaterialCreateInput:
    name: str
    category: str
    description: str | None = None
    status: MaterialStatus = MaterialStatus.ACTIVE


@strawberry.input
class MaterialUpdateInput:
    name: str | None = None
    category: str | None = None
    description: str | None = None
    status: MaterialStatus | None = None


def _to_material(document: dict[str, Any]) -> Material:
    return Material(
        id=document["id"],
        name=document["name"],
        category=document["category"],
        description=document.get("description"),
        status=MaterialStatus(document["status"]),
        created_at=document["created_at"],
        updated_at=document["updated_at"],
    )


@strawberry.type
class Query:
    @strawberry.field
    async def materials(
        self,
        category: str | None = None,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Material]:
        documents = await list_materials(
            category=category,
            skip=skip,
            limit=limit,
        )
        return [_to_material(document) for document in documents]

    @strawberry.field
    async def material(self, id: strawberry.ID) -> Material | None:
        document = await get_material(str(id))
        return _to_material(document) if document else None


@strawberry.type
class Mutation:
    @strawberry.mutation
    async def create_material(self, input: MaterialCreateInput) -> Material:
        data = MaterialCreateModel(
            name=input.name,
            category=input.category,
            description=input.description,
            status=MaterialStatusModel(input.status.value),
        )
        try:
            document = await create_material(data)
        except MaterialAlreadyExistsError as error:
            raise GraphQLError(str(error)) from error
        return _to_material(document)

    @strawberry.mutation
    async def update_material(
        self,
        id: strawberry.ID,
        input: MaterialUpdateInput,
    ) -> Material:
        data = MaterialUpdateModel(
            name=input.name,
            category=input.category,
            description=input.description,
            status=(
                MaterialStatusModel(input.status.value)
                if input.status is not None
                else None
            ),
        )
        try:
            document = await update_material(str(id), data)
        except MaterialAlreadyExistsError as error:
            raise GraphQLError(str(error)) from error

        if document is None:
            raise GraphQLError("Material no encontrado")
        return _to_material(document)

    @strawberry.mutation
    async def delete_material(self, id: strawberry.ID) -> bool:
        return await delete_material(str(id))


schema = strawberry.Schema(query=Query, mutation=Mutation)
