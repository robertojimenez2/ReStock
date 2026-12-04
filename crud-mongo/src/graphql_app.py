from contextlib import asynccontextmanager

from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from database import client, init_indexes
from graphql_schema import schema


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_indexes()
    yield
    client.close()


graphql_router = GraphQLRouter(schema)

app = FastAPI(
    title="ReStockMX MongoDB CRUD - GraphQL",
    description="CRUD de materiales sobre MongoDB expuesto como API GraphQL.",
    version="0.1.0",
    lifespan=lifespan,
)
app.include_router(graphql_router, prefix="/graphql")


@app.get("/health")
async def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "restock-crud-graphql",
        "database": "mongodb",
    }
