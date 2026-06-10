from api.database.connection import execute_query

class DireccionModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT * FROM TDireccion")

    @staticmethod
    def get_by_id(dir_id):
        return execute_query("SELECT * FROM TDireccion WHERE nDireccionID = %s", (dir_id,), fetchall=False)

    @staticmethod
    def create(via_principal, numero, detalle, municipio_fk):
        return execute_query("INSERT INTO TDireccion (cViaPrincipal, cNumero, cDetalle, nMunicipioFK) VALUES (%s, %s, %s, %s)", 
                             (via_principal, numero, detalle, municipio_fk))

    @staticmethod
    def update(dir_id, via_principal, numero, detalle, municipio_fk):
        return execute_query("UPDATE TDireccion SET cViaPrincipal = %s, cNumero = %s, cDetalle = %s, nMunicipioFK = %s WHERE nDireccionID = %s", 
                             (via_principal, numero, detalle, municipio_fk, dir_id))

    @staticmethod
    def delete(dir_id):
        return execute_query("DELETE FROM TDireccion WHERE nDireccionID = %s", (dir_id,))
