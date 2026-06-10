from api.database.connection import execute_query

class ProductosModel:
    @staticmethod
    def get_all():
        query = """
            SELECT p.*, c.cNombre AS cCategoriaNombre, t.cNombre AS cTiendaNombre
            FROM TProductos p
            LEFT JOIN TCategoria c ON p.nCategoriaFK = c.nCategoriaID
            JOIN TTiendas t ON p.nTiendaFK = t.nTiendaID
        """
        return execute_query(query)

    @staticmethod
    def get_by_id(producto_id):
        return execute_query("SELECT * FROM TProductos WHERE nProductoID = %s", (producto_id,), fetchall=False)

    @staticmethod
    def get_by_tienda(tienda_id):
        query = """
            SELECT p.*, c.cNombre AS cCategoriaNombre
            FROM TProductos p
            LEFT JOIN TCategoria c ON p.nCategoriaFK = c.nCategoriaID
            WHERE p.nTiendaFK = %s
        """
        return execute_query(query, (tienda_id,))

    @staticmethod
    def create(nombre, descripcion, precio, stock, categoria_fk, tienda_fk):
        return execute_query("INSERT INTO TProductos (cNombre, cDescripcion, nPrecio, nStock, nCategoriaFK, nTiendaFK) VALUES (%s, %s, %s, %s, %s, %s)", 
                             (nombre, descripcion, precio, stock, categoria_fk, tienda_fk))

    @staticmethod
    def update(producto_id, nombre, descripcion, precio, stock, categoria_fk, tienda_fk):
        return execute_query("UPDATE TProductos SET cNombre = %s, cDescripcion = %s, nPrecio = %s, nStock = %s, nCategoriaFK = %s, nTiendaFK = %s WHERE nProductoID = %s", 
                             (nombre, descripcion, precio, stock, categoria_fk, tienda_fk, producto_id))

    @staticmethod
    def delete(producto_id):
        return execute_query("DELETE FROM TProductos WHERE nProductoID = %s", (producto_id,))
