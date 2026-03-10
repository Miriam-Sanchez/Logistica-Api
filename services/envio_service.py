from repositories.envio_repository import insertar_envio, obtener_envios

def crear_envio(numero_guia: str, destino: str, peso_kg: float):
    id_generado = insertar_envio(numero_guia, destino, peso_kg)
    if id_generado is None:
        return None
    return {
        "id": id_generado,
        "numero_guia": numero_guia,
        "destino": destino,
        "peso_kg": peso_kg
    }

def listar_envios():
    return obtener_envios()