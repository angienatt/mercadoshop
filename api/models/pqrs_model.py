from api.database.connection import execute_query

class PQRSModel:
    @staticmethod
    def get_all():
        query = """
            SELECT p.*, c.cNombre AS cClienteNombre, c.cApellido AS cClienteApellido, t.cNombre AS cTiendaNombre
            FROM TPQRS p
            JOIN TUsuarioCliente c ON p.nClienteFK = c.nClienteID
            JOIN TTiendas t ON p.nTiendaFK = t.nTiendaID
            ORDER BY p.dFechaCreacion DESC
        """
        return execute_query(query)

    @staticmethod
    def get_by_id(pqrs_id):
        query = """
            SELECT p.*, c.cNombre AS cClienteNombre, c.cApellido AS cClienteApellido, t.cNombre AS cTiendaNombre
            FROM TPQRS p
            JOIN TUsuarioCliente c ON p.nClienteFK = c.nClienteID
            JOIN TTiendas t ON p.nTiendaFK = t.nTiendaID
            WHERE p.nPQRSID = %s
        """
        return execute_query(query, (pqrs_id,), fetchall=False)

    @staticmethod
    def get_by_cliente(cliente_id):
        query = """
            SELECT p.*, t.cNombre AS cTiendaNombre
            FROM TPQRS p
            JOIN TTiendas t ON p.nTiendaFK = t.nTiendaID
            WHERE p.nClienteFK = %s
            ORDER BY p.dFechaCreacion DESC
        """
        return execute_query(query, (cliente_id,))

    @staticmethod
    def get_by_tienda(tienda_id):
        query = """
            SELECT p.*, c.cNombre AS cClienteNombre, c.cApellido AS cClienteApellido
            FROM TPQRS p
            JOIN TUsuarioCliente c ON p.nClienteFK = c.nClienteID
            WHERE p.nTiendaFK = %s
            ORDER BY p.dFechaCreacion DESC
        """
        return execute_query(query, (tienda_id,))

    @staticmethod
    def create(cliente_id, tienda_id, asunto):
        return execute_query("INSERT INTO TPQRS (nClienteFK, nTiendaFK, cAsunto) VALUES (%s, %s, %s)", 
                             (cliente_id, tienda_id, asunto))

    @staticmethod
    def update_status(pqrs_id, estado):
        return execute_query("UPDATE TPQRS SET cEstado = %s WHERE nPQRSID = %s", (estado, pqrs_id))
