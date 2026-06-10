import secrets
from api.models.usuario_admin_model import UsuarioAdminModel
from api.models.usuario_cliente_model import UsuarioClienteModel
from api.models.trabajador_model import TrabajadorModel
from api.models.roles_model import RolesModel
from api.auth_helper import check_password_hash

class AuthController:
    @staticmethod
    def login(email, password, role_type):
        """
        Autentica a un usuario según su rol: 'admin', 'cliente' o 'trabajador'.
        Retorna un dict con la información del usuario y un token de sesión si es exitoso.
        """
        user = None
        user_id_field = None
        user_name = ""
        user_role = role_type

        if role_type == 'admin':
            user = UsuarioAdminModel.get_by_email(email)
            user_id_field = 'nAdminID'
            if user:
                user_name = user['cNombre']
        elif role_type == 'cliente':
            user = UsuarioClienteModel.get_by_email(email)
            user_id_field = 'nClienteID'
            if user:
                user_name = f"{user['cNombre']} {user['cApellido']}"
        elif role_type == 'trabajador':
            user = TrabajadorModel.get_by_email(email)
            user_id_field = 'nTrabajadorID'
            if user:
                user_name = f"{user['cNombre']} {user['cApellido']}"
                # Obtener el nombre del rol del trabajador
                rol = RolesModel.get_by_id(user['nRolFK'])
                if rol:
                    user_role = rol['cNombre']

        if not user:
            return {"success": False, "message": "Usuario no encontrado."}

        # Verificar contraseña
        if check_password_hash(user['cPasswordHash'], password):
            user_id = user[user_id_field]
            # Generar token nativo simple: "rol_type:user_id:hex_token"
            token = f"{role_type}:{user_id}:{secrets.token_hex(8)}"
            return {
                "success": True,
                "message": "Login exitoso.",
                "token": token,
                "user": {
                    "id": user_id,
                    "nombre": user_name,
                    "email": user['cEmail'],
                    "rol": user_role
                }
            }
        else:
            return {"success": False, "message": "Contraseña incorrecta."}

    @staticmethod
    def parse_token(token):
        """Valida un token nativo y retorna (role_type, user_id)."""
        if not token:
            return None, None
        try:
            parts = token.split(":")
            if len(parts) != 3:
                return None, None
            role_type, user_id, _ = parts
            return role_type, int(user_id)
        except Exception:
            return None, None
