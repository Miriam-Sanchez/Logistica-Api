from database.connection import get_connection

def insertar_envio(numero_guia: str, destino: str, peso_kg: float):
    connection = get_connection()
    if connection is None:
        return None
    try:
        cursor = connection.cursor()
        sql = "INSERT INTO envios (numero_guia, destino, peso_kg) VALUES (%s, %s, %s)"
        valores = (numero_guia, destino, peso_kg)
        cursor.execute(sql, valores)
        connection.commit()
        return cursor.lastrowid
    except Exception as e:
        print(f"Error al insertar: {e}")
        return None
    finally:
        cursor.close()
        connection.close()

def obtener_envios():
    connection = get_connection()
    if connection is None:
        return []
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM envios")
        return cursor.fetchall()
    except Exception as e:
        print(f"Error al obtener: {e}")
        return []
    finally:
        cursor.close()
        connection.close()