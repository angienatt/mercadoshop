from api.database.connection import execute_query

class TiendasModel:
    @staticmethod
    def get_all():
        query = """
            SELECT t.*, d.cViaPrincipal, d.cNumero, d.cDetalle, m.cNombre AS cMunicipioNombre, dep.cNombre AS cDepartamentoNombre
            FROM TTiendas t
            LEFT JOIN TDireccion d ON t.nDireccionFK = d.nDireccionID
            LEFT JOIN TMunicipio m ON d.nMunicipioFK = m.nMunicipioID
            LEFT JOIN TDepartamento dep ON m.nDepartamentoFK = dep.nDepartamentoID
        """
        return execute_query(query)

    @staticmethod
    def get_by_id(tienda_id):
        query = """
            SELECT t.*, d.cViaPrincipal, d.cNumero, d.cDetalle, d.nMunicipioFK, m.nDepartamentoFK
            FROM TTiendas t
            LEFT JOIN TDireccion d ON t.nDireccionFK = d.nDireccionID
            LEFT JOIN TMunicipio m ON d.nMunicipioFK = m.nMunicipioID
            WHERE t.nTiendaID = %s
        """
        return execute_query(query, (tienda_id,), fetchall=False)

    @staticmethod
    def create(nombre, descripcion, direccion_fk):
        return execute_query("INSERT INTO TTiendas (cNombre, cDescripcion, nDireccionFK) VALUES (%s, %s, %s)", 
                             (nombre, descripcion, direccion_fk))

    @staticmethod
    def update(tienda_id, nombre, descripcion, direccion_fk):
        return execute_query("UPDATE TTiendas SET cNombre = %s, cDescripcion = %s, nDireccionFK = %s WHERE nTiendaID = %s", 
                             (nombre, descripcion, direccion_fk, tienda_id))

    @staticmethod
    def delete(tienda_id):
        return execute_query("DELETE FROM TTiendas WHERE nTiendaID = %s", (tienda_id,))
