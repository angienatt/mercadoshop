from api.database.connection import execute_query

class RolesModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT * FROM TRoles")

    @staticmethod
    def get_by_id(rol_id):
        return execute_query("SELECT * FROM TRoles WHERE nRolID = %s", (rol_id,), fetchall=False)

    @staticmethod
    def create(nombre):
        return execute_query("INSERT INTO TRoles (cNombre) VALUES (%s)", (nombre,))

    @staticmethod
    def update(rol_id, nombre):
        return execute_query("UPDATE TRoles SET cNombre = %s WHERE nRolID = %s", (nombre, rol_id))

    @staticmethod
    def delete(rol_id):
        return execute_query("DELETE FROM TRoles WHERE nRolID = %s", (rol_id,))
