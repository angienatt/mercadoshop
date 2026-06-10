from api.models.trabajador_model import TrabajadorModel
from api.models.trabajador_tienda_model import TrabajadorTiendaModel
from api.auth_helper import generate_password_hash

class TrabajadorController:
    @staticmethod
    def get_all():
        workers = TrabajadorModel.get_all()
        # Para cada trabajador, buscar su tienda asociada
        for w in workers:
            tiendas = TrabajadorTiendaModel.get_by_trabajador(w['nTrabajadorID'])
            w['tienda'] = tiendas[0] if tiendas else None
        return workers

    @staticmethod
    def get_by_id(trabajador_id):
        worker = TrabajadorModel.get_by_id(trabajador_id)
        if not worker:
            return {"success": False, "message": "Trabajador no encontrado."}
        tiendas = TrabajadorTiendaModel.get_by_trabajador(trabajador_id)
        worker['tienda'] = tiendas[0] if tiendas else None
        if 'cPasswordHash' in worker:
            del worker['cPasswordHash']
        return {"success": True, "data": worker}

    @staticmethod
    def create(nombre, apellido, email, password, rol_fk, tienda_id=None):
        if not nombre or not apellido or not email or not password or not rol_fk:
            return {"success": False, "message": "Faltan campos obligatorios."}
        # Verificar si el correo ya existe
        existing = TrabajadorModel.get_by_email(email)
        if existing:
            return {"success": False, "message": "El correo ya está registrado."}
        try:
            password_hash = generate_password_hash(password)
            trabajador_id = TrabajadorModel.create(nombre, apellido, email, password_hash, rol_fk)
            # Asociar a la tienda si se suministra
            if tienda_id:
                TrabajadorTiendaModel.associate(trabajador_id, tienda_id)
            return {"success": True, "message": "Trabajador creado exitosamente.", "id": trabajador_id}
        except Exception as e:
            return {"success": False, "message": f"Error al crear trabajador: {str(e)}"}

    @staticmethod
    def update(trabajador_id, nombre, apellido, email, rol_fk, tienda_id=None, password=None):
        if not nombre or not apellido or not email or not rol_fk:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            password_hash = generate_password_hash(password) if password else None
            TrabajadorModel.update(trabajador_id, nombre, apellido, email, rol_fk, password_hash)
            
            # Asociar o desasociar tienda
            if tienda_id:
                TrabajadorTiendaModel.associate(trabajador_id, tienda_id)
            else:
                # Quitar asociación si no se provee tienda
                tiendas = TrabajadorTiendaModel.get_by_trabajador(trabajador_id)
                if tiendas:
                    TrabajadorTiendaModel.dissociate(trabajador_id, tiendas[0]['nTiendaFK'])
            
            return {"success": True, "message": "Trabajador actualizado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar trabajador: {str(e)}"}

    @staticmethod
    def delete(trabajador_id):
        try:
            TrabajadorModel.delete(trabajador_id)
            return {"success": True, "message": "Trabajador eliminado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar trabajador: {str(e)}"}
