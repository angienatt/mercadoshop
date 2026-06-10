from api.database.connection import execute_query

class CategoriaModel:
    @staticmethod
    def get_all():
        return execute_query("SELECT * FROM TCategoria")

    @staticmethod
    def get_by_id(cat_id):
        return execute_query("SELECT * FROM TCategoria WHERE nCategoriaID = %s", (cat_id,), fetchall=False)

    @staticmethod
    def create(nombre, descripcion):
        return execute_query("INSERT INTO TCategoria (cNombre, cDescripcion) VALUES (%s, %s)", (nombre, descripcion))

    @staticmethod
    def update(cat_id, nombre, descripcion):
        return execute_query("UPDATE TCategoria SET cNombre = %s, cDescripcion = %s WHERE nCategoriaID = %s", 
                             (nombre, descripcion, cat_id))

    @staticmethod
    def delete(cat_id):
        return execute_query("DELETE FROM TCategoria WHERE nCategoriaID = %s", (cat_id,))
