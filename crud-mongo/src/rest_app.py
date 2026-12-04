from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query, status

from database import client, init_indexes
from models import MaterialCreate, MaterialOut, MaterialUpdate
from repository import (
    MaterialAlreadyExistsError,
    create_material,
    delete_material,
    get_material,
    list_materials,
    update_material,
)


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_indexes()
    yield
    client.close()


app = FastAPI(
    title="ReStockMX MongoDB CRUD - REST",
    description="CRUD de materiales sobre MongoDB expuesto como API REST.",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "restock-crud-rest",
        "database": "mongodb",
    }


@app.get("/materials", response_model=list[MaterialOut])
async def list_materials_endpoint(
    category: str | None = Query(default=None, max_length=100),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=200),
) -> list[MaterialOut]:
    return await list_materials(category=category, skip=skip, limit=limit)


@app.get("/materials/{material_id}", response_model=MaterialOut)
async def get_material_endpoint(material_id: str) -> MaterialOut:
    material = await get_material(material_id)
    if material is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material no encontrado",
        )
    return material


@app.post(
    "/materials",
    response_model=MaterialOut,
    status_code=status.HTTP_201_CREATED,
)
async def create_material_endpoint(data: MaterialCreate) -> MaterialOut:
    try:
        return await create_material(data)
    except MaterialAlreadyExistsError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        ) from error


@app.patch("/materials/{material_id}", response_model=MaterialOut)
async def update_material_endpoint(
    material_id: str,
    data: MaterialUpdate,
) -> MaterialOut:
    try:
        material = await update_material(material_id, data)
    except MaterialAlreadyExistsError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error),
        ) from error

    if material is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material no encontrado",
        )
    return material


@app.delete("/materials/{material_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_material_endpoint(material_id: str) -> None:
    deleted = await delete_material(material_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Material no encontrado",
        )
