from api.models.roles_model import RolesModel

class RolesController:
    @staticmethod
    def get_all():
        return RolesModel.get_all()

    @staticmethod
    def get_by_id(rol_id):
        rol = RolesModel.get_by_id(rol_id)
        if not rol:
            return {"success": False, "message": "Rol no encontrado."}
        return {"success": True, "data": rol}

    @staticmethod
    def create(nombre):
        if not nombre:
            return {"success": False, "message": "El nombre es obligatorio."}
        try:
            rol_id = RolesModel.create(nombre)
            return {"success": True, "message": "Rol creado exitosamente.", "id": rol_id}
        except Exception as e:
            return {"success": False, "message": f"Error al crear rol: {str(e)}"}

    @staticmethod
    def update(rol_id, nombre):
        if not nombre:
            return {"success": False, "message": "El nombre es obligatorio."}
        try:
            existing = RolesModel.get_by_id(rol_id)
            if not existing:
                return {"success": False, "message": "Rol no encontrado."}
            RolesModel.update(rol_id, nombre)
            return {"success": True, "message": "Rol actualizado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar rol: {str(e)}"}

    @staticmethod
    def delete(rol_id):
        try:
            existing = RolesModel.get_by_id(rol_id)
            if not existing:
                return {"success": False, "message": "Rol no encontrado."}
            RolesModel.delete(rol_id)
            return {"success": True, "message": "Rol eliminado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar rol: {str(e)}"}
