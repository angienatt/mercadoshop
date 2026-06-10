from api.models.estado_pedido_model import EstadoPedidoModel

class EstadoPedidoController:
    @staticmethod
    def get_all():
        return EstadoPedidoModel.get_all()

    @staticmethod
    def get_by_id(est_id):
        est = EstadoPedidoModel.get_by_id(est_id)
        if not est:
            return {"success": False, "message": "Estado no encontrado."}
        return {"success": True, "data": est}

    @staticmethod
    def create(nombre):
        if not nombre:
            return {"success": False, "message": "El nombre es obligatorio."}
        try:
            est_id = EstadoPedidoModel.create(nombre)
            return {"success": True, "message": "Estado creado exitosamente.", "id": est_id}
        except Exception as e:
            return {"success": False, "message": f"Error al crear estado: {str(e)}"}

    @staticmethod
    def update(est_id, nombre):
        if not nombre:
            return {"success": False, "message": "El nombre es obligatorio."}
        try:
            existing = EstadoPedidoModel.get_by_id(est_id)
            if not existing:
                return {"success": False, "message": "Estado no encontrado."}
            EstadoPedidoModel.update(est_id, nombre)
            return {"success": True, "message": "Estado actualizado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar estado: {str(e)}"}

    @staticmethod
    def delete(est_id):
        try:
            existing = EstadoPedidoModel.get_by_id(est_id)
            if not existing:
                return {"success": False, "message": "Estado no encontrado."}
            EstadoPedidoModel.delete(est_id)
            return {"success": True, "message": "Estado eliminado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar estado: {str(e)}"}
