from api.database.connection import execute_query

class CarritoModel:
    @staticmethod
    def get_by_cliente(cliente_id):
        query = """
            SELECT c.*, p.cNombre, p.cDescripcion, p.nPrecio, p.nStock, p.nTiendaFK, t.cNombre AS cTiendaNombre
            FROM TCarrito c
            JOIN TProductos p ON c.nProductoFK = p.nProductoID
            JOIN TTiendas t ON p.nTiendaFK = t.nTiendaID
            WHERE c.nClienteFK = %s
        """
        return execute_query(query, (cliente_id,))

    @staticmethod
    def add_item(cliente_id, producto_id, cantidad):
        # Verificar si el producto ya está en el carrito
        existing = execute_query("SELECT nCarritoID, nCantidad FROM TCarrito WHERE nClienteFK = %s AND nProductoFK = %s", 
                                 (cliente_id, producto_id), fetchall=False)
        if existing:
            nueva_cantidad = existing['nCantidad'] + cantidad
            return execute_query("UPDATE TCarrito SET nCantidad = %s WHERE nCarritoID = %s", 
                                 (nueva_cantidad, existing['nCarritoID']))
        else:
            return execute_query("INSERT INTO TCarrito (nClienteFK, nProductoFK, nCantidad) VALUES (%s, %s, %s)", 
                                 (cliente_id, producto_id, cantidad))

    @staticmethod
    def update_quantity(carrito_id, cantidad):
        return execute_query("UPDATE TCarrito SET nCantidad = %s WHERE nCarritoID = %s", (cantidad, carrito_id))

    @staticmethod
    def remove_item(carrito_id):
        return execute_query("DELETE FROM TCarrito WHERE nCarritoID = %s", (carrito_id,))

    @staticmethod
    def clear_cart(cliente_id):
        return execute_query("DELETE FROM TCarrito WHERE nClienteFK = %s", (cliente_id,))
