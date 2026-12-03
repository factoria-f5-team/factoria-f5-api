from fastapi import FastAPI
from app.routers import requests   #esto es la linea (nueva) que he agregado 

app = FastAPI(
    
    title="Factoría F5 API",
    description="API REST para la gestión de solicitudes y miembros del equipo.",
    version="1.0.0"
)
app.include_router(requests.router)

@app.get("/")
def inicio():
    return {"message": "Factoría F5 API funcionando"}
