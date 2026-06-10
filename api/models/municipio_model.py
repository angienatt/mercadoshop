from api.database.connection import execute_query

class MunicipioModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT * FROM TMunicipio")

    @staticmethod
    def get_by_id(mun_id):
        return execute_query("SELECT * FROM TMunicipio WHERE nMunicipioID = %s", (mun_id,), fetchall=False)

    @staticmethod
    def get_by_departamento(dep_id):
        return execute_query("SELECT * FROM TMunicipio WHERE nDepartamentoFK = %s", (dep_id,))

    @staticmethod
    def create(nombre, dep_fk):
        return execute_query("INSERT INTO TMunicipio (cNombre, nDepartamentoFK) VALUES (%s, %s)", (nombre, dep_fk))

    @staticmethod
    def update(mun_id, nombre, dep_fk):
        return execute_query("UPDATE TMunicipio SET cNombre = %s, nDepartamentoFK = %s WHERE nMunicipioID = %s", 
                             (nombre, dep_fk, mun_id))

    @staticmethod
    def delete(mun_id):
        return execute_query("DELETE FROM TMunicipio WHERE nMunicipioID = %s", (mun_id,))
