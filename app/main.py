from fastapi import FastAPI
  
from app.config.cloudinary import configure_cloudinary
from fastapi.middleware.cors import CORSMiddleware
from app.routers import requests, assets, team_members

app = FastAPI(
    title="Factoría F5 API",
    description="API REST para la gestión de solicitudes y miembros del equipo.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "https://factoria-f5-fronted.vercel.app",
    ],
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(requests.router)
app.include_router(assets.router)
app.include_router(team_members.router)

configure_cloudinary()

@app.get("/")
def inicio():
    return {"message": "Factoría F5 API funcionando"}
