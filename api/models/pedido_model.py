from api.database.connection import execute_query

class PedidoModel:
    @staticmethod
    def get_all():
        query = """
            SELECT p.*, c.cNombre, c.cApellido, e.cNombre AS cEstadoNombre
            FROM TPedido p
            JOIN TUsuarioCliente c ON p.nClienteFK = c.nClienteID
            JOIN TEstadoPedido e ON p.nEstadoPedidoFK = e.nEstadoPedidoID
            ORDER BY p.dFecha DESC
        """
        return execute_query(query)

    @staticmethod
    def get_by_id(pedido_id):
        query = """
            SELECT p.*, c.cNombre, c.cApellido, c.cEmail, e.cNombre AS cEstadoNombre,
                   d.cViaPrincipal, d.cNumero, d.cDetalle, m.cNombre AS cMunicipioNombre
            FROM TPedido p
            JOIN TUsuarioCliente c ON p.nClienteFK = c.nClienteID
            JOIN TEstadoPedido e ON p.nEstadoPedidoFK = e.nEstadoPedidoID
            LEFT JOIN TDireccion d ON p.nDireccionFK = d.nDireccionID
            LEFT JOIN TMunicipio m ON d.nMunicipioFK = m.nMunicipioID
            WHERE p.nPedidoID = %s
        """
        return execute_query(query, (pedido_id,), fetchall=False)

    @staticmethod
    def get_by_cliente(cliente_id):
        query = """
            SELECT p.*, e.cNombre AS cEstadoNombre
            FROM TPedido p
            JOIN TEstadoPedido e ON p.nEstadoPedidoFK = e.nEstadoPedidoID
            WHERE p.nClienteFK = %s
            ORDER BY p.dFecha DESC
        """
        return execute_query(query, (cliente_id,))

    @staticmethod
    def get_by_tienda(tienda_id):
        # Retorna pedidos únicos que contienen al menos un producto de la tienda
        query = """
            SELECT DISTINCT p.*, c.cNombre, c.cApellido, e.cNombre AS cEstadoNombre
            FROM TPedido p
            JOIN TUsuarioCliente c ON p.nClienteFK = c.nClienteID
            JOIN TEstadoPedido e ON p.nEstadoPedidoFK = e.nEstadoPedidoID
            JOIN TDetallePedido dp ON p.nPedidoID = dp.nPedidoFK
            JOIN TProductos pr ON dp.nProductoFK = pr.nProductoID
            WHERE pr.nTiendaFK = %s
            ORDER BY p.dFecha DESC
        """
        return execute_query(query, (tienda_id,))

    @staticmethod
    def create(cliente_id, estado_pedido_fk, total, direccion_fk):
        return execute_query("INSERT INTO TPedido (nClienteFK, nEstadoPedidoFK, nTotal, nDireccionFK) VALUES (%s, %s, %s, %s)", 
                             (cliente_id, estado_pedido_fk, total, direccion_fk))

    @staticmethod
    def update_status(pedido_id, estado_pedido_fk):
        return execute_query("UPDATE TPedido SET nEstadoPedidoFK = %s WHERE nPedidoID = %s", 
                             (estado_pedido_fk, pedido_id))
