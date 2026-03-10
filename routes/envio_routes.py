from fastapi import APIRouter, HTTPException
from schemas.envio_schema import EnvioCreate, EnvioResponse
from services.envio_service import crear_envio, listar_envios

router = APIRouter(prefix="/envios", tags=["Envios"])

@router.post("/", response_model=EnvioResponse, status_code=201)
def post_envio(envio: EnvioCreate):
    resultado = crear_envio(envio.numero_guia, envio.destino, envio.peso_kg)
    if resultado is None:
        raise HTTPException(status_code=500, detail="Error al insertar el envío")
    return resultado

@router.get("/", response_model=list[EnvioResponse])
def get_envios():
    envios = listar_envios()
    if envios is None:
        raise HTTPException(status_code=500, detail="Error al obtener los envíos")
    return envios