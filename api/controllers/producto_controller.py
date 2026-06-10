from api.models.productos_model import ProductosModel

class ProductoController:
    @staticmethod
    def get_all():
        return ProductosModel.get_all()

    @staticmethod
    def get_by_id(producto_id):
        producto = ProductosModel.get_by_id(producto_id)
        if not producto:
            return {"success": False, "message": "Producto no encontrado."}
        return {"success": True, "data": producto}

    @staticmethod
    def get_by_tienda(tienda_id):
        return ProductosModel.get_by_tienda(tienda_id)

    @staticmethod
    def create(nombre, descripcion, precio, stock, categoria_fk, tienda_fk):
        if not nombre or precio is None or stock is None or not tienda_fk:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            # Validaciones básicas
            if float(precio) < 0:
                return {"success": False, "message": "El precio no puede ser negativo."}
            if int(stock) < 0:
                return {"success": False, "message": "El stock no puede ser negativo."}
                
            producto_id = ProductosModel.create(nombre, descripcion, precio, stock, categoria_fk, tienda_fk)
            return {"success": True, "message": "Producto creado exitosamente.", "id": producto_id}
        except Exception as e:
            return {"success": False, "message": f"Error al crear producto: {str(e)}"}

    @staticmethod
    def update(producto_id, nombre, descripcion, precio, stock, categoria_fk, tienda_fk):
        if not nombre or precio is None or stock is None or not tienda_fk:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            if float(precio) < 0:
                return {"success": False, "message": "El precio no puede ser negativo."}
            if int(stock) < 0:
                return {"success": False, "message": "El stock no puede ser negativo."}
                
            existing = ProductosModel.get_by_id(producto_id)
            if not existing:
                return {"success": False, "message": "Producto no encontrado."}
                
            ProductosModel.update(producto_id, nombre, descripcion, precio, stock, categoria_fk, tienda_fk)
            return {"success": True, "message": "Producto actualizado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar producto: {str(e)}"}

    @staticmethod
    def delete(producto_id):
        try:
            existing = ProductosModel.get_by_id(producto_id)
            if not existing:
                return {"success": False, "message": "Producto no encontrado."}
            ProductosModel.delete(producto_id)
            return {"success": True, "message": "Producto eliminado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar producto: {str(e)}"}
