from api.database.connection import execute_query

class HiloPQRSModel:
    @staticmethod
    def get_by_pqrs(pqrs_id):
        # Consulta que unifica los nombres de los remitentes usando LEFT JOINs condicionales
        query = """
            SELECT h.*, 
                   CASE 
                     WHEN h.cRemitenteType = 'Cliente' THEN uc.cNombre
                     WHEN h.cRemitenteType = 'Trabajador' THEN tr.cNombre
                     WHEN h.cRemitenteType = 'Admin' THEN ua.cNombre
                   END AS cNombreRemitente,
                   CASE 
                     WHEN h.cRemitenteType = 'Cliente' THEN uc.cApellido
                     WHEN h.cRemitenteType = 'Trabajador' THEN tr.cApellido
                     ELSE ''
                   END AS cApellidoRemitente
            FROM THiloPQRS h
            LEFT JOIN TUsuarioCliente uc ON h.cRemitenteType = 'Cliente' AND h.nRemitenteID = uc.nClienteID
            LEFT JOIN TTrabajador tr ON h.cRemitenteType = 'Trabajador' AND h.nRemitenteID = tr.nTrabajadorID
            LEFT JOIN TUsuarioAdmin ua ON h.cRemitenteType = 'Admin' AND h.nRemitenteID = ua.nAdminID
            WHERE h.nPQRSID = %s
            ORDER BY h.dFecha ASC
        """
        return execute_query(query, (pqrs_id,))

    @staticmethod
    def create_message(pqrs_id, remitente_type, remitente_id, mensaje):
        return execute_query("INSERT INTO THiloPQRS (nPQRSID, cRemitenteType, nRemitenteID, cMensaje) VALUES (%s, %s, %s, %s)", 
                             (pqrs_id, remitente_type, remitente_id, mensaje))
