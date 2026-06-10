from api.database.connection import execute_query

class UsuarioClienteModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT nClienteID, cNombre, cApellido, cEmail, cTelefono FROM TUsuarioCliente")

    @staticmethod
    def get_by_id(cli_id):
        return execute_query("SELECT * FROM TUsuarioCliente WHERE nClienteID = %s", (cli_id,), fetchall=False)

    @staticmethod
    def get_by_email(email):
        return execute_query("SELECT * FROM TUsuarioCliente WHERE cEmail = %s", (email,), fetchall=False)

    @staticmethod
    def create(nombre, apellido, email, password_hash, telefono):
        return execute_query("INSERT INTO TUsuarioCliente (cNombre, cApellido, cEmail, cPasswordHash, cTelefono) VALUES (%s, %s, %s, %s, %s)", 
                             (nombre, apellido, email, password_hash, telefono))

    @staticmethod
    def update(cli_id, nombre, apellido, email, telefono, password_hash=None):
        if password_hash:
            return execute_query("UPDATE TUsuarioCliente SET cNombre = %s, cApellido = %s, cEmail = %s, cTelefono = %s, cPasswordHash = %s WHERE nClienteID = %s", 
                                 (nombre, apellido, email, telefono, password_hash, cli_id))
        else:
            return execute_query("UPDATE TUsuarioCliente SET cNombre = %s, cApellido = %s, cEmail = %s, cTelefono = %s WHERE nClienteID = %s", 
                                 (nombre, apellido, email, telefono, cli_id))

    @staticmethod
    def delete(cli_id):
        return execute_query("DELETE FROM TUsuarioCliente WHERE nClienteID = %s", (cli_id,))
