from api.database.connection import execute_query

class DireccionClienteModel:
    @staticmethod
    def get_by_cliente(cliente_id):
        # Retorna todas las direcciones asociadas a un cliente con detalles de municipio y departamento
        query = """
            SELECT d.*, m.cNombre AS cMunicipioNombre, dep.cNombre AS cDepartamentoNombre 
            FROM TDireccionCliente dc
            JOIN TDireccion d ON dc.nDireccionFK = d.nDireccionID
            JOIN TMunicipio m ON d.nMunicipioFK = m.nMunicipioID
            JOIN TDepartamento dep ON m.nDepartamentoFK = dep.nDepartamentoID
            WHERE dc.nClienteFK = %s
        """
        return execute_query(query, (cliente_id,))

    @staticmethod
    def associate(cliente_id, direccion_id):
        return execute_query("INSERT INTO TDireccionCliente (nClienteFK, nDireccionFK) VALUES (%s, %s)", 
                             (cliente_id, direccion_id))

    @staticmethod
    def dissociate(cliente_id, direccion_id):
        return execute_query("DELETE FROM TDireccionCliente WHERE nClienteFK = %s AND nDireccionFK = %s", 
                             (cliente_id, direccion_id))
