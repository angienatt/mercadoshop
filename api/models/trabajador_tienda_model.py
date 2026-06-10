from api.database.connection import execute_query

class TrabajadorTiendaModel:
    @staticmethod
    def get_by_trabajador(trabajador_id):
        query = """
            SELECT tt.*, t.cNombre AS cTiendaNombre 
            FROM TTrabajadorTienda tt
            JOIN TTiendas t ON tt.nTiendaFK = t.nTiendaID
            WHERE tt.nTrabajadorFK = %s
        """
        return execute_query(query, (trabajador_id,))

    @staticmethod
    def get_by_tienda(tienda_id):
        query = """
            SELECT tt.*, tr.cNombre, tr.cApellido, tr.cEmail 
            FROM TTrabajadorTienda tt
            JOIN TTrabajador tr ON tt.nTrabajadorFK = tr.nTrabajadorID
            WHERE tt.nTiendaFK = %s
        """
        return execute_query(query, (tienda_id,))

    @staticmethod
    def associate(trabajador_id, tienda_id):
        # Primero eliminar asociaciones previas si un trabajador solo puede estar en una tienda
        execute_query("DELETE FROM TTrabajadorTienda WHERE nTrabajadorFK = %s", (trabajador_id,))
        return execute_query("INSERT INTO TTrabajadorTienda (nTrabajadorFK, nTiendaFK) VALUES (%s, %s)", 
                             (trabajador_id, tienda_id))

    @staticmethod
    def dissociate(trabajador_id, tienda_id):
        return execute_query("DELETE FROM TTrabajadorTienda WHERE nTrabajadorFK = %s AND nTiendaFK = %s", 
                             (trabajador_id, tienda_id))
