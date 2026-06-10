from api.database.connection import execute_query

class DetallePedidoModel:
    @staticmethod
    def get_by_pedido(pedido_id):
        query = """
            SELECT dp.*, p.cNombre, p.cDescripcion, p.nTiendaFK, t.cNombre AS cTiendaNombre
            FROM TDetallePedido dp
            JOIN TProductos p ON dp.nProductoFK = p.nProductoID
            JOIN TTiendas t ON p.nTiendaFK = t.nTiendaID
            WHERE dp.nPedidoFK = %s
        """
        return execute_query(query, (pedido_id,))

    @staticmethod
    def get_by_pedido_and_tienda(pedido_id, tienda_id):
        query = """
            SELECT dp.*, p.cNombre, p.cDescripcion
            FROM TDetallePedido dp
            JOIN TProductos p ON dp.nProductoFK = p.nProductoID
            WHERE dp.nPedidoFK = %s AND p.nTiendaFK = %s
        """
        return execute_query(query, (pedido_id, tienda_id))

    @staticmethod
    def create(pedido_id, producto_id, cantidad, precio_unitario):
        return execute_query("INSERT INTO TDetallePedido (nPedidoFK, nProductoFK, nCantidad, nPrecioUnitario) VALUES (%s, %s, %s, %s)", 
                             (pedido_id, producto_id, cantidad, precio_unitario))
