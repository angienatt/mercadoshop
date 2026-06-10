from api.models.usuario_cliente_model import UsuarioClienteModel
from api.models.direccion_cliente_model import DireccionClienteModel
from api.models.direccion_model import DireccionModel
from api.auth_helper import generate_password_hash

class ClienteController:
    @staticmethod
    def get_all():
        return UsuarioClienteModel.get_all()

    @staticmethod
    def get_by_id(cliente_id):
        cliente = UsuarioClienteModel.get_by_id(cliente_id)
        if not cliente:
            return {"success": False, "message": "Cliente no encontrado."}
        # Quitar el password hash de la respuesta por seguridad
        if 'cPasswordHash' in cliente:
            del cliente['cPasswordHash']
        return {"success": True, "data": cliente}

    @staticmethod
    def create(nombre, apellido, email, password, telefono):
        if not nombre or not apellido or not email or not password:
            return {"success": False, "message": "Faltan campos obligatorios."}
        # Verificar si ya existe
        existing = UsuarioClienteModel.get_by_email(email)
        if existing:
            return {"success": False, "message": "El correo ya está registrado."}
        try:
            password_hash = generate_password_hash(password)
            cliente_id = UsuarioClienteModel.create(nombre, apellido, email, password_hash, telefono)
            return {"success": True, "message": "Cliente registrado exitosamente.", "id": cliente_id}
        except Exception as e:
            return {"success": False, "message": f"Error al registrar cliente: {str(e)}"}

    @staticmethod
    def update(cliente_id, nombre, apellido, email, telefono, password=None):
        if not nombre or not apellido or not email:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            password_hash = generate_password_hash(password) if password else None
            UsuarioClienteModel.update(cliente_id, nombre, apellido, email, telefono, password_hash)
            return {"success": True, "message": "Perfil actualizado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al actualizar perfil: {str(e)}"}

    @staticmethod
    def delete(cliente_id):
        try:
            # Obtener direcciones del cliente para eliminarlas también
            dirs = DireccionClienteModel.get_by_cliente(cliente_id)
            UsuarioClienteModel.delete(cliente_id)
            for d in dirs:
                DireccionModel.delete(d['nDireccionID'])
            return {"success": True, "message": "Cliente eliminado exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar cliente: {str(e)}"}

    @staticmethod
    def get_addresses(cliente_id):
        try:
            dirs = DireccionClienteModel.get_by_cliente(cliente_id)
            return {"success": True, "data": dirs}
        except Exception as e:
            return {"success": False, "message": f"Error al obtener direcciones: {str(e)}"}

    @staticmethod
    def add_address(cliente_id, via_principal, numero, detalle, municipio_fk):
        if not via_principal or not numero or not municipio_fk:
            return {"success": False, "message": "Faltan campos obligatorios."}
        try:
            dir_id = DireccionModel.create(via_principal, numero, detalle, municipio_fk)
            DireccionClienteModel.associate(cliente_id, dir_id)
            return {"success": True, "message": "Dirección agregada exitosamente.", "id": dir_id}
        except Exception as e:
            return {"success": False, "message": f"Error al agregar dirección: {str(e)}"}

    @staticmethod
    def remove_address(cliente_id, direccion_id):
        try:
            DireccionClienteModel.dissociate(cliente_id, direccion_id)
            DireccionModel.delete(direccion_id)
            return {"success": True, "message": "Dirección eliminada exitosamente."}
        except Exception as e:
            return {"success": False, "message": f"Error al eliminar dirección: {str(e)}"}
