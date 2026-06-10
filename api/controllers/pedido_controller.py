from api.models.pedido_model import PedidoModel
from api.models.detalle_pedido_model import DetallePedidoModel
from api.models.carrito_model import CarritoModel
from api.models.productos_model import ProductosModel
from api.models.transaccion_pasarela_model import TransaccionPasarelaModel

class PedidoController:
    @staticmethod
    def get_all():
        return PedidoModel.get_all()

    @staticmethod
    def get_by_id(pedido_id):
        pedido = PedidoModel.get_by_id(pedido_id)
        if not pedido:
            return {"success": False, "message": "Pedido no encontrado."}
        
        detalles = DetallePedidoModel.get_by_pedido(pedido_id)
        pedido['detalles'] = detalles
        
        pagos = TransaccionPasarelaModel.get_by_pedido(pedido_id)
        pedido['pagos'] = pagos
        
        return {"success": True, "data": pedido}

    @staticmethod
    def get_by_cliente(cliente_id):
        return PedidoModel.get_by_cliente(cliente_id)

    @staticmethod
    def get_by_tienda(tienda_id):
        return PedidoModel.get_by_tienda(tienda_id)

    @staticmethod
    def create_order(cliente_id, direccion_id, metodo_pago):
        if not direccion_id or not metodo_pago:
            return {"success": False, "message": "Dirección y método de pago obligatorios."}
            
        try:
            # 1. Obtener el carrito
            items = CarritoModel.get_by_cliente(cliente_id)
            if not items:
                return {"success": False, "message": "El carrito está vacío."}
                
            # 2. Verificar stock
            for item in items:
                prod = ProductosModel.get_by_id(item['nProductoFK'])
                if not prod or prod['nStock'] < item['nCantidad']:
                    return {"success": False, "message": f"Stock insuficiente para: {item['cNombre']}."}
            
            # 3. Calcular total
            total = sum(float(item['nPrecio']) * int(item['nCantidad']) for item in items)
            
            # 4. Crear el Pedido (Estado 1 = Pendiente)
            pedido_id = PedidoModel.create(cliente_id, 1, total, direccion_id)
            
            # 5. Crear detalles y actualizar stock
            for item in items:
                # Detalle
                DetallePedidoModel.create(pedido_id, item['nProductoFK'], item['nCantidad'], item['nPrecio'])
                # Stock
                prod = ProductosModel.get_by_id(item['nProductoFK'])
                nuevo_stock = prod['nStock'] - item['nCantidad']
                # Actualizar producto
                ProductosModel.update(prod['nProductoID'], prod['cNombre'], prod['cDescripcion'], 
                                      prod['nPrecio'], nuevo_stock, prod['nCategoriaFK'], prod['nTiendaFK'])
            
            # 6. Registrar la transacción en pasarela
            TransaccionPasarelaModel.create(pedido_id, metodo_pago, "Aprobado")  # Autoaprobado para simplicidad
            
            # Actualizar estado del pedido a 2 = Pagado ya que la transacción se aprobó
            PedidoModel.update_status(pedido_id, 2)
            
            # 7. Vaciar el carrito
            CarritoModel.clear_cart(cliente_id)
            
            return {"success": True, "message": "Pedido realizado y pagado con éxito.", "pedido_id": pedido_id}
            
        except Exception as e:
            return {"success": False, "message": f"Error al procesar el pedido: {str(e)}"}

    @staticmethod
    def update_status(pedido_id, estado_id):
        if not estado_id:
            return {"success": False, "message": "El estado es obligatorio."}
        try:
            existing = PedidoModel.get_by_id(pedido_id)
            if not existing:
                return {"success": False, "message": "Pedido no encontrado."}
            PedidoModel.update_status(pedido_id, estado_id)
            return {"success": True, "message": "Estado de pedido actualizado."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar estado: {str(e)}"}
