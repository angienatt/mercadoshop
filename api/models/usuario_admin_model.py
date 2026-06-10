from api.database.connection import execute_query

class UsuarioAdminModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT nAdminID, cNombre, cEmail FROM TUsuarioAdmin")

    @staticmethod
    def get_by_id(admin_id):
        return execute_query("SELECT * FROM TUsuarioAdmin WHERE nAdminID = %s", (admin_id,), fetchall=False)

    @staticmethod
    def get_by_email(email):
        return execute_query("SELECT * FROM TUsuarioAdmin WHERE cEmail = %s", (email,), fetchall=False)

    @staticmethod
    def create(nombre, email, password_hash):
        return execute_query("INSERT INTO TUsuarioAdmin (cNombre, cEmail, cPasswordHash) VALUES (%s, %s, %s)", 
                             (nombre, email, password_hash))

    @staticmethod
    def update(admin_id, nombre, email, password_hash=None):
        if password_hash:
            return execute_query("UPDATE TUsuarioAdmin SET cNombre = %s, cEmail = %s, cPasswordHash = %s WHERE nAdminID = %s", 
                                 (nombre, email, password_hash, admin_id))
        else:
            return execute_query("UPDATE TUsuarioAdmin SET cNombre = %s, cEmail = %s WHERE nAdminID = %s", 
                                 (nombre, email, admin_id))

    @staticmethod
    def delete(admin_id):
        return execute_query("DELETE FROM TUsuarioAdmin WHERE nAdminID = %s", (admin_id,))
