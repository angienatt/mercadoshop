import mysql.connector
from api.config.db_config import DB_CONFIG

def get_connection():
    """Retorna una nueva conexión activa a la base de datos MySQL."""
    return mysql.connector.connect(**DB_CONFIG)

def execute_query(query: str, params: tuple = None, fetchall: bool = True):
    """Ejecuta una consulta SQL y retorna los resultados (para SELECT) o el ID generado (para INSERT/UPDATE/DELETE)."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)  # Retorna las filas como diccionarios
    try:
        cursor.execute(query, params or ())
        # Identificar si la consulta es de tipo lectura (SELECT o SHOW)
        clean_query = query.strip().upper()
        if clean_query.startswith("SELECT") or clean_query.startswith("SHOW"):
            result = cursor.fetchall() if fetchall else cursor.fetchone()
            return result
        else:
            conn.commit()
            last_id = cursor.lastrowid
            # Para consultas que no retornan ID pero sí modificaron filas, podemos retornar rowcount
            return last_id if last_id else cursor.rowcount
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        cursor.close()
        conn.close()
