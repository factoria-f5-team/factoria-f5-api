from fastapi import FastAPI
from app.routers import assets_router

app = FastAPI(
    title="Assets API",
    description="API para gestionar assets (esquemas Pydantic, servicio y endpoints CRUD).",
    version="1.0.0",
)

app.include_router(assets_router)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}