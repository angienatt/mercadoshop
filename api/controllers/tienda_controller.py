from api.models.tiendas_model import TiendasModel
from api.models.direccion_model import DireccionModel

class TiendaController:
    @staticmethod
    def get_all():
        return TiendasModel.get_all()

    @staticmethod
    def get_by_id(tienda_id):
        tienda = TiendasModel.get_by_id(tienda_id)
        if not tienda:
            return {"success": False, "message": "Tienda no encontrada."}
        return {"success": True, "data": tienda}

    @staticmethod
    def create(nombre, descripcion, via_principal, numero, detalle, municipio_fk):
        if not nombre or not via_principal or not numero or not municipio_fk:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            # 1. Crear la dirección
            direccion_id = DireccionModel.create(via_principal, numero, detalle, municipio_fk)
            # 2. Crear la tienda
            tienda_id = TiendasModel.create(nombre, descripcion, direccion_id)
            return {"success": True, "message": "Tienda creada exitosamente.", "id": tienda_id}
        except Exception as e:
            return {"success": False, "message": f"Error al crear tienda: {str(e)}"}

    @staticmethod
    def update(tienda_id, nombre, descripcion, via_principal, numero, detalle, municipio_fk):
        if not nombre or not via_principal or not numero or not municipio_fk:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            # 1. Obtener la tienda para saber su direccion_fk
            tienda = TiendasModel.get_by_id(tienda_id)
            if not tienda:
                return {"success": False, "message": "Tienda no encontrada."}
            
            direccion_id = tienda['nDireccionFK']
            # 2. Si no tiene dirección (caso raro), crearla. Si tiene, actualizarla.
            if not direccion_id:
                direccion_id = DireccionModel.create(via_principal, numero, detalle, municipio_fk)
            else:
                DireccionModel.update(direccion_id, via_principal, numero, detalle, municipio_fk)
            
            # 3. Actualizar la tienda
            TiendasModel.update(tienda_id, nombre, descripcion, direccion_id)
            return {"success": True, "message": "Tienda actualizada exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar tienda: {str(e)}"}

    @staticmethod
    def delete(tienda_id):
        try:
            tienda = TiendasModel.get_by_id(tienda_id)
            if not tienda:
                return {"success": False, "message": "Tienda no encontrada."}
            # Eliminar la tienda
            TiendasModel.delete(tienda_id)
            # Eliminar la dirección asociada
            if tienda['nDireccionFK']:
                DireccionModel.delete(tienda['nDireccionFK'])
            return {"success": True, "message": "Tienda eliminada exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar tienda: {str(e)}"}
