from fastapi import FastAPI
<<<<<<< Updated upstream
from app.routers import requests,assets, team_members   
=======
from app.routers import requests
>>>>>>> Stashed changes

app = FastAPI(

    title="Factoría F5 API",
    description="API REST para la gestión de solicitudes y miembros del equipo.",
    version="1.0.0"
)
app.include_router(requests.router)
app.include_router(assets.router)
app.include_router(team_members.router)


@app.get("/")
def inicio():
    return {"message": "Factoría F5 API funcionando"}
