from api.models.categoria_model import CategoriaModel

class CategoriaController:
    @staticmethod
    def get_all():
        return CategoriaModel.get_all()

    @staticmethod
    def get_by_id(cat_id):
        cat = CategoriaModel.get_by_id(cat_id)
        if not cat:
            return {"success": False, "message": "Categoría no encontrada."}
        return {"success": True, "data": cat}

    @staticmethod
    def create(nombre, descripcion):
        if not nombre:
            return {"success": False, "message": "El nombre es obligatorio."}
        try:
            cat_id = CategoriaModel.create(nombre, descripcion)
            return {"success": True, "message": "Categoría creada exitosamente.", "id": cat_id}
        except Exception as e:
            return {"success": False, "message": f"Error al crear categoría: {str(e)}"}

    @staticmethod
    def update(cat_id, nombre, descripcion):
        if not nombre:
            return {"success": False, "message": "El nombre es obligatorio."}
        try:
            existing = CategoriaModel.get_by_id(cat_id)
            if not existing:
                return {"success": False, "message": "Categoría no encontrada."}
            CategoriaModel.update(cat_id, nombre, descripcion)
            return {"success": True, "message": "Categoría actualizada exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar categoría: {str(e)}"}

    @staticmethod
    def delete(cat_id):
        try:
            existing = CategoriaModel.get_by_id(cat_id)
            if not existing:
                return {"success": False, "message": "Categoría no encontrada."}
            CategoriaModel.delete(cat_id)
            return {"success": True, "message": "Categoría eliminada exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar categoría: {str(e)}"}
