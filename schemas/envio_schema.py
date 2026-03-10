from pydantic import BaseModel

class EnvioCreate(BaseModel):
    numero_guia: str
    destino: str
    peso_kg: float

class EnvioResponse(BaseModel):
    id: int
    numero_guia: str
    destino: str
    peso_kg: float

    class Config:
        from_attributes = True