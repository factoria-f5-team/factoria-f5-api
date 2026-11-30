from fastapi import FastAPI

app = FastAPI(
    title="Factoría F5 API",
    description="API REST para la gestión de solicitudes y miembros del equipo.",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {"message": "Factoría F5 API funcionando"}
