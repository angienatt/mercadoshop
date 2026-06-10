from api.database.connection import execute_query

class TrabajadorModel:
    @staticmethod
    def get_all():
        query = """
            SELECT t.nTrabajadorID, t.cNombre, t.cApellido, t.cEmail, t.nRolFK, r.cNombre AS cRolNombre
            FROM TTrabajador t
            LEFT JOIN TRoles r ON t.nRolFK = r.nRolID
        """
        return execute_query(query)

    @staticmethod
    def get_by_id(trabajador_id):
        return execute_query("SELECT * FROM TTrabajador WHERE nTrabajadorID = %s", (trabajador_id,), fetchall=False)

    @staticmethod
    def get_by_email(email):
        return execute_query("SELECT * FROM TTrabajador WHERE cEmail = %s", (email,), fetchall=False)

    @staticmethod
    def create(nombre, apellido, email, password_hash, rol_fk):
        return execute_query("INSERT INTO TTrabajador (cNombre, cApellido, cEmail, cPasswordHash, nRolFK) VALUES (%s, %s, %s, %s, %s)", 
                             (nombre, apellido, email, password_hash, rol_fk))

    @staticmethod
    def update(trabajador_id, nombre, apellido, email, rol_fk, password_hash=None):
        if password_hash:
            return execute_query("UPDATE TTrabajador SET cNombre = %s, cApellido = %s, cEmail = %s, nRolFK = %s, cPasswordHash = %s WHERE nTrabajadorID = %s", 
                                 (nombre, apellido, email, rol_fk, password_hash, trabajador_id))
        else:
            return execute_query("UPDATE TTrabajador SET cNombre = %s, cApellido = %s, cEmail = %s, nRolFK = %s WHERE nTrabajadorID = %s", 
                                 (nombre, apellido, email, rol_fk, trabajador_id))

    @staticmethod
    def delete(trabajador_id):
        return execute_query("DELETE FROM TTrabajador WHERE nTrabajadorID = %s", (trabajador_id,))
