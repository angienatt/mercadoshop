from api.database.connection import execute_query

class TiendaAdminModel:
    @staticmethod
    def get_by_admin(admin_id):
        query = """
            SELECT ta.*, t.cNombre AS cTiendaNombre 
            FROM TTiendaAdmin ta
            JOIN TTiendas t ON ta.nTiendaFK = t.nTiendaID
            WHERE ta.nAdminFK = %s
        """
        return execute_query(query, (admin_id,))

    @staticmethod
    def associate(admin_id, tienda_id):
        return execute_query("INSERT INTO TTiendaAdmin (nAdminFK, nTiendaFK) VALUES (%s, %s)", 
                             (admin_id, tienda_id))

    @staticmethod
    def dissociate(admin_id, tienda_id):
        return execute_query("DELETE FROM TTiendaAdmin WHERE nAdminFK = %s AND nTiendaFK = %s", 
                             (admin_id, tienda_id))
