from fastapi import FastAPI
from routes.envio_routes import router

app = FastAPI(
    title="Logística API",
    description="API para administrar envíos",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de Logística"}
