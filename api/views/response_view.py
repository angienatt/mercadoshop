import json
import urllib.parse
from http.server import BaseHTTPRequestHandler

# Importar todos los controladores
from api.controllers.auth_controller import AuthController
from api.controllers.tienda_controller import TiendaController
from api.controllers.cliente_controller import ClienteController
from api.controllers.trabajador_controller import TrabajadorController
from api.controllers.producto_controller import ProductoController
from api.controllers.categoria_controller import CategoriaController
from api.controllers.pedido_controller import PedidoController
from api.controllers.pqrs_controller import PQRSController
from api.controllers.estado_pedido_controller import EstadoPedidoController
from api.controllers.roles_controller import RolesController

# Importar algunos modelos necesarios para endpoints rápidos de lectura
from api.models.departamento_model import DepartamentoModel
from api.models.municipio_model import MunicipioModel
from api.models.carrito_model import CarritoModel
from api.models.usuario_admin_model import UsuarioAdminModel
from api.auth_helper import generate_password_hash

class APIRequestHandler(BaseHTTPRequestHandler):
    def _send_response(self, data, status=200):
        """Envía una respuesta JSON estandarizada con cabeceras CORS."""
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()
        self.wfile.write(json.dumps(data, default=str).encode('utf-8'))

    def do_OPTIONS(self):
        """Maneja peticiones de preflight CORS (OPTIONS)."""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
        self.end_headers()

    def _get_request_body(self):
        """Lee y parsea el cuerpo de la petición como JSON."""
        try:
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length == 0:
                return {}
            body_bytes = self.rfile.read(content_length)
            return json.loads(body_bytes.decode('utf-8'))
        except Exception:
            return {}

    def do_GET(self):
        """Maneja todas las rutas GET."""
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path.strip("/")
        parts = path.split("/")

        # ROUTING GET
        try:
            # 0. Raíz y Favicon
            if path == "":
                self._send_response({
                    "success": True, 
                    "message": "Bienvenido a la API REST de MercadoShop MVP", 
                    "status": "online"
                })
                return
            if path == "favicon.ico":
                self._send_response({"success": True}, 200)
                return
            # 1. Login
            if path == "login":
                self._send_response({"error": "Method not allowed"}, 405)
                return

            # 2. Tiendas
            if path == "tiendas":
                data = TiendaController.get_all()
                self._send_response(data)
                return
            elif len(parts) == 2 and parts[0] == "tiendas":
                res = TiendaController.get_by_id(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 404)
                return

            # 3. Productos
            if path == "productos":
                data = ProductoController.get_all()
                self._send_response(data)
                return
            elif len(parts) == 3 and parts[0] == "productos" and parts[1] == "tienda":
                data = ProductoController.get_by_tienda(int(parts[2]))
                self._send_response(data)
                return
            elif len(parts) == 2 and parts[0] == "productos":
                res = ProductoController.get_by_id(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 404)
                return

            # 4. Categorías
            if path == "categorias":
                data = CategoriaController.get_all()
                self._send_response(data)
                return
            elif len(parts) == 2 and parts[0] == "categorias":
                res = CategoriaController.get_by_id(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 404)
                return

            # 5. Pedidos
            if path == "pedidos":
                data = PedidoController.get_all()
                self._send_response(data)
                return
            elif len(parts) == 3 and parts[0] == "pedidos" and parts[1] == "cliente":
                data = PedidoController.get_by_cliente(int(parts[2]))
                self._send_response(data)
                return
            elif len(parts) == 3 and parts[0] == "pedidos" and parts[1] == "tienda":
                data = PedidoController.get_by_tienda(int(parts[2]))
                self._send_response(data)
                return
            elif len(parts) == 2 and parts[0] == "pedidos":
                res = PedidoController.get_by_id(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 404)
                return

            # 6. PQRS
            if path == "pqrs":
                data = PQRSController.get_all()
                self._send_response(data)
                return
            elif len(parts) == 3 and parts[0] == "pqrs" and parts[1] == "cliente":
                data = PQRSController.get_by_cliente(int(parts[2]))
                self._send_response(data)
                return
            elif len(parts) == 3 and parts[0] == "pqrs" and parts[1] == "tienda":
                data = PQRSController.get_by_tienda(int(parts[2]))
                self._send_response(data)
                return
            elif len(parts) == 2 and parts[0] == "pqrs":
                res = PQRSController.get_by_id(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 404)
                return

            # 7. Clientes y Direcciones
            if path == "clientes":
                data = ClienteController.get_all()
                self._send_response(data)
                return
            elif len(parts) == 3 and parts[0] == "clientes" and parts[2] == "direcciones":
                res = ClienteController.get_addresses(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 400)
                return
            elif len(parts) == 2 and parts[0] == "clientes":
                res = ClienteController.get_by_id(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 404)
                return

            # 8. Trabajadores
            if path == "trabajadores":
                data = TrabajadorController.get_all()
                self._send_response(data)
                return
            elif len(parts) == 2 and parts[0] == "trabajador":
                res = TrabajadorController.get_by_id(int(parts[1]))
                self._send_response(res["data"] if res["success"] else res, 200 if res["success"] else 404)
                return

            # 9. Roles
            if path == "roles":
                data = RolesController.get_all()
                self._send_response(data)
                return

            # 10. Estados pedido
            if path == "estados":
                data = EstadoPedidoController.get_all()
                self._send_response(data)
                return

            # 11. Carrito
            if len(parts) == 2 and parts[0] == "carrito":
                data = CarritoModel.get_by_cliente(int(parts[1]))
                self._send_response(data)
                return

            # 12. Auxiliares (Departamentos / Municipios)
            if path == "departamentos":
                self._send_response(DepartamentoModel.get_all())
                return
            if path == "municipios":
                self._send_response(MunicipioModel.get_all())
                return
            if len(parts) == 3 and parts[0] == "municipios" and parts[1] == "departamento":
                self._send_response(MunicipioModel.get_by_departamento(int(parts[2])))
                return

            # 13. Admins
            if path == "admins":
                self._send_response(UsuarioAdminModel.get_all())
                return

            # Si no coincide
            self._send_response({"error": f"Route GET /{path} not found"}, 404)

        except Exception as e:
            self._send_response({"error": str(e)}, 500)

    def do_POST(self):
        """Maneja todas las rutas POST."""
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path.strip("/")
        parts = path.split("/")
        body = self._get_request_body()

        try:
            # 1. Login
            if path == "login":
                res = AuthController.login(body.get('email'), body.get('password'), body.get('role_type'))
                self._send_response(res, 200 if res["success"] else 401)
                return

            # 2. Tiendas
            if path == "tiendas":
                res = TiendaController.create(
                    body.get('cNombre'), body.get('cDescripcion'), 
                    body.get('cViaPrincipal'), body.get('cNumero'), 
                    body.get('cDetalle'), body.get('nMunicipioFK')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 3. Productos
            if path == "productos":
                res = ProductoController.create(
                    body.get('cNombre'), body.get('cDescripcion'),
                    body.get('nPrecio'), body.get('nStock'),
                    body.get('nCategoriaFK'), body.get('nTiendaFK')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 4. Categorías
            if path == "categorias":
                res = CategoriaController.create(body.get('cNombre'), body.get('cDescripcion'))
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 5. Clientes
            if path == "clientes":
                res = ClienteController.create(
                    body.get('cNombre'), body.get('cApellido'),
                    body.get('cEmail'), body.get('cPassword'),
                    body.get('cTelefono')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return
            elif len(parts) == 3 and parts[0] == "clientes" and parts[2] == "direcciones":
                res = ClienteController.add_address(
                    int(parts[1]), body.get('cViaPrincipal'),
                    body.get('cNumero'), body.get('cDetalle'),
                    body.get('nMunicipioFK')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 6. Trabajadores
            if path == "trabajadores":
                res = TrabajadorController.create(
                    body.get('cNombre'), body.get('cApellido'),
                    body.get('cEmail'), body.get('cPassword'),
                    body.get('nRolFK'), body.get('nTiendaFK')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 7. Pedidos (Checkout)
            if path == "pedidos":
                res = PedidoController.create_order(
                    body.get('nClienteFK'), body.get('nDireccionFK'), body.get('cMetodoPago')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 8. PQRS
            if path == "pqrs":
                res = PQRSController.create(
                    body.get('nClienteFK'), body.get('nTiendaFK'),
                    body.get('cAsunto'), body.get('cMensajeInicial')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return
            elif len(parts) == 3 and parts[0] == "pqrs" and parts[2] == "reply":
                res = PQRSController.add_reply(
                    int(parts[1]), body.get('cRemitenteType'),
                    body.get('nRemitenteID'), body.get('cMensaje')
                )
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 9. Carrito
            if path == "carrito":
                res = CarritoModel.add_item(
                    body.get('nClienteFK'), body.get('nProductoFK'), body.get('nCantidad', 1)
                )
                self._send_response({"success": True, "message": "Producto agregado al carrito.", "id": res})
                return

            # 10. Roles
            if path == "roles":
                res = RolesController.create(body.get('cNombre'))
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 11. Estados
            if path == "estados":
                res = EstadoPedidoController.create(body.get('cNombre'))
                self._send_response(res, 201 if res["success"] else 400)
                return

            # 12. Admins
            if path == "admins":
                pwd_hash = generate_password_hash(body.get('cPassword'))
                res_id = UsuarioAdminModel.create(body.get('cNombre'), body.get('cEmail'), pwd_hash)
                self._send_response({"success": True, "message": "Admin creado exitosamente.", "id": res_id}, 201)
                return

            self._send_response({"error": f"Route POST /{path} not found"}, 404)

        except Exception as e:
            self._send_response({"error": str(e)}, 500)

    def do_PUT(self):
        """Maneja todas las rutas PUT."""
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path.strip("/")
        parts = path.split("/")
        body = self._get_request_body()

        try:
            # 1. Tiendas
            if len(parts) == 2 and parts[0] == "tiendas":
                res = TiendaController.update(
                    int(parts[1]), body.get('cNombre'), body.get('cDescripcion'),
                    body.get('cViaPrincipal'), body.get('cNumero'),
                    body.get('cDetalle'), body.get('nMunicipioFK')
                )
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 2. Productos
            if len(parts) == 2 and parts[0] == "productos":
                res = ProductoController.update(
                    int(parts[1]), body.get('cNombre'), body.get('cDescripcion'),
                    body.get('nPrecio'), body.get('nStock'),
                    body.get('nCategoriaFK'), body.get('nTiendaFK')
                )
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 3. Categorías
            if len(parts) == 2 and parts[0] == "categorias":
                res = CategoriaController.update(
                    int(parts[1]), body.get('cNombre'), body.get('cDescripcion')
                )
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 4. Clientes
            if len(parts) == 2 and parts[0] == "clientes":
                res = ClienteController.update(
                    int(parts[1]), body.get('cNombre'), body.get('cApellido'),
                    body.get('cEmail'), body.get('cTelefono'), body.get('cPassword')
                )
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 5. Trabajadores
            if len(parts) == 2 and parts[0] == "trabajadores":
                res = TrabajadorController.update(
                    int(parts[1]), body.get('cNombre'), body.get('cApellido'),
                    body.get('cEmail'), body.get('nRolFK'), body.get('nTiendaFK'),
                    body.get('cPassword')
                )
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 6. Pedidos (Actualizar Estado)
            if len(parts) == 2 and parts[0] == "pedidos":
                res = PedidoController.update_status(int(parts[1]), body.get('nEstadoPedidoFK'))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 7. PQRS (Cerrar)
            if len(parts) == 3 and parts[0] == "pqrs" and parts[2] == "close":
                res = PQRSController.close_pqrs(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 8. Carrito (Actualizar Cantidad)
            if len(parts) == 2 and parts[0] == "carrito":
                res = CarritoModel.update_quantity(int(parts[1]), body.get('nCantidad'))
                self._send_response({"success": True, "message": "Cantidad del carrito actualizada."})
                return

            # 9. Roles
            if len(parts) == 2 and parts[0] == "roles":
                res = RolesController.update(int(parts[1]), body.get('cNombre'))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 10. Estados
            if len(parts) == 2 and parts[0] == "estados":
                res = EstadoPedidoController.update(int(parts[1]), body.get('cNombre'))
                self._send_response(res, 200 if res["success"] else 400)
                return

            self._send_response({"error": f"Route PUT /{path} not found"}, 404)

        except Exception as e:
            self._send_response({"error": str(e)}, 500)

    def do_DELETE(self):
        """Maneja todas las rutas DELETE."""
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path.strip("/")
        parts = path.split("/")

        try:
            # 1. Tiendas
            if len(parts) == 2 and parts[0] == "tiendas":
                res = TiendaController.delete(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 2. Productos
            if len(parts) == 2 and parts[0] == "productos":
                res = ProductoController.delete(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 3. Categorías
            if len(parts) == 2 and parts[0] == "categorias":
                res = CategoriaController.delete(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 4. Clientes
            if len(parts) == 2 and parts[0] == "clientes":
                res = ClienteController.delete(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return
            # Eliminar dirección específica del cliente
            elif len(parts) == 4 and parts[0] == "clientes" and parts[2] == "direcciones":
                res = ClienteController.remove_address(int(parts[1]), int(parts[3]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 5. Trabajadores
            if len(parts) == 2 and parts[0] == "trabajadores":
                res = TrabajadorController.delete(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 6. Carrito (Eliminar Item)
            if len(parts) == 2 and parts[0] == "carrito":
                CarritoModel.remove_item(int(parts[1]))
                self._send_response({"success": True, "message": "Producto removido del carrito."})
                return

            # 7. Roles
            if len(parts) == 2 and parts[0] == "roles":
                res = RolesController.delete(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 8. Estados
            if len(parts) == 2 and parts[0] == "estados":
                res = EstadoPedidoController.delete(int(parts[1]))
                self._send_response(res, 200 if res["success"] else 400)
                return

            # 9. Admins
            if len(parts) == 2 and parts[0] == "admins":
                UsuarioAdminModel.delete(int(parts[1]))
                self._send_response({"success": True, "message": "Admin eliminado con éxito."})
                return

            self._send_response({"error": f"Route DELETE /{path} not found"}, 404)

        except Exception as e:
            self._send_response({"error": str(e)}, 500)
