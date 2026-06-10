from api.database.connection import execute_query

class DepartamentoModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT * FROM TDepartamento")

    @staticmethod
    def get_by_id(dep_id):
        return execute_query("SELECT * FROM TDepartamento WHERE nDepartamentoID = %s", (dep_id,), fetchall=False)

    @staticmethod
    def create(nombre):
        return execute_query("INSERT INTO TDepartamento (cNombre) VALUES (%s)", (nombre,))

    @staticmethod
    def update(dep_id, nombre):
        return execute_query("UPDATE TDepartamento SET cNombre = %s WHERE nDepartamentoID = %s", (nombre, dep_id))

    @staticmethod
    def delete(dep_id):
        return execute_query("DELETE FROM TDepartamento WHERE nDepartamentoID = %s", (dep_id,))
