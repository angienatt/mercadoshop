import sys
import os
import mysql.connector

# Permitir importaciones relativas añadiendo el directorio raíz al PATH
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from api.database.connection import execute_query
from api.config.db_config import DB_CONFIG
from api.auth_helper import generate_password_hash

def ensure_schema_exists():
    """Crea la base de datos y el esquema si aún no existen."""
    cfg = DB_CONFIG.copy()
    db_name = cfg.pop("database")
    conn = mysql.connector.connect(**cfg)
    cursor = conn.cursor()
    try:
        schema_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")
        with open(schema_file, "r", encoding="utf-8") as f:
            raw_sql = f.read()
        # Eliminar comentarios y dividir en sentencias SQL individuales
        lines = []
        for line in raw_sql.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("--"):
                continue
            lines.append(stripped)
        combined = " ".join(lines)
        for statement in combined.split(";"):
            stmt = statement.strip()
            if stmt:
                cursor.execute(stmt)
        conn.commit()
    finally:
        cursor.close()
        conn.close()


def seed_database():
    print("🌱 Iniciando carga de datos iniciales (seeding)...")
    
    try:
        print("-> Asegurando que la base de datos y el esquema existen...")
        ensure_schema_exists()
        # Limpiar base de datos antes de sembrar para evitar duplicados
        print("-> Limpiando tablas para evitar registros duplicados...")
        execute_query("SET FOREIGN_KEY_CHECKS = 0")
        tables = [
            "THiloPQRS", "TPQRS", "TTiendaAdmin", "TUsuarioAdmin", 
            "TTransaccionPasarela", "TDetallePedido", "TPedido", 
            "TTrabajadorTienda", "TTrabajador", "TProductos", 
            "TTiendas", "TCarrito", "TDireccionCliente", 
            "TUsuarioCliente", "TCategoria", "TRoles", 
            "TEstadoPedido", "TDireccion", "TMunicipio", "TDepartamento"
        ]
        for table in tables:
            execute_query(f"DELETE FROM {table}")
            execute_query(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
        execute_query("SET FOREIGN_KEY_CHECKS = 1")

        # 1. TDepartamento
        print("-> Insertando Departamentos...")
        santander_id = execute_query("INSERT INTO TDepartamento (cNombre) VALUES (%s)", ("Santander",))
        cundinamarca_id = execute_query("INSERT INTO TDepartamento (cNombre) VALUES (%s)", ("Cundinamarca",))
        antioquia_id = execute_query("INSERT INTO TDepartamento (cNombre) VALUES (%s)", ("Antioquia",))
        
        # 2. TMunicipio
        print("-> Insertando Municipios...")
        execute_query("INSERT INTO TMunicipio (cNombre, nDepartamentoFK) VALUES (%s, %s)", ("Bucaramanga", santander_id))
        execute_query("INSERT INTO TMunicipio (cNombre, nDepartamentoFK) VALUES (%s, %s)", ("Floridablanca", santander_id))
        execute_query("INSERT INTO TMunicipio (cNombre, nDepartamentoFK) VALUES (%s, %s)", ("Bogotá", cundinamarca_id))
        execute_query("INSERT INTO TMunicipio (cNombre, nDepartamentoFK) VALUES (%s, %s)", ("Chía", cundinamarca_id))
        execute_query("INSERT INTO TMunicipio (cNombre, nDepartamentoFK) VALUES (%s, %s)", ("Medellín", antioquia_id))
        execute_query("INSERT INTO TMunicipio (cNombre, nDepartamentoFK) VALUES (%s, %s)", ("Envigado", antioquia_id))
        
        # Obtener IDs de municipio
        muns = execute_query("SELECT nMunicipioID, cNombre FROM TMunicipio")
        mun_ids = {m['cNombre']: m['nMunicipioID'] for m in muns}
        
        # 3. TDireccion
        print("-> Insertando Direcciones...")
        dir1_id = execute_query("INSERT INTO TDireccion (cViaPrincipal, cNumero, cDetalle, nMunicipioFK) VALUES (%s, %s, %s, %s)", 
                                ("Calle 36", "15-24", "Piso 2", mun_ids["Bucaramanga"]))
        dir2_id = execute_query("INSERT INTO TDireccion (cViaPrincipal, cNumero, cDetalle, nMunicipioFK) VALUES (%s, %s, %s, %s)", 
                                ("Carrera 12", "5-40", "Local 102", mun_ids["Floridablanca"]))
        dir3_id = execute_query("INSERT INTO TDireccion (cViaPrincipal, cNumero, cDetalle, nMunicipioFK) VALUES (%s, %s, %s, %s)", 
                                ("Calle 100", "19-50", "Oficina 401", mun_ids["Bogotá"]))
        dir4_id = execute_query("INSERT INTO TDireccion (cViaPrincipal, cNumero, cDetalle, nMunicipioFK) VALUES (%s, %s, %s, %s)", 
                                ("Carrera 43A", "10-25", "Apto 502", mun_ids["Medellín"]))
        
        # 4. TEstadoPedido
        print("-> Insertando Estados de Pedido...")
        execute_query("INSERT INTO TEstadoPedido (cNombre) VALUES (%s)", ("Pendiente",))
        execute_query("INSERT INTO TEstadoPedido (cNombre) VALUES (%s)", ("Pagado",))
        execute_query("INSERT INTO TEstadoPedido (cNombre) VALUES (%s)", ("Despachado",))
        execute_query("INSERT INTO TEstadoPedido (cNombre) VALUES (%s)", ("Entregado",))
        execute_query("INSERT INTO TEstadoPedido (cNombre) VALUES (%s)", ("Cancelado",))
        
        # 5. TRoles
        print("-> Insertando Roles...")
        execute_query("INSERT INTO TRoles (cNombre) VALUES (%s)", ("SuperAdmin",))
        execute_query("INSERT INTO TRoles (cNombre) VALUES (%s)", ("TiendaAdmin",))
        execute_query("INSERT INTO TRoles (cNombre) VALUES (%s)", ("Trabajador",))
        
        # Obtener IDs de Roles
        roles = execute_query("SELECT nRolID, cNombre FROM TRoles")
        role_ids = {r['cNombre']: r['nRolID'] for r in roles}
        
        # 6. TCategoria
        print("-> Insertando Categorías...")
        cat_tec_id = execute_query("INSERT INTO TCategoria (cNombre, cDescripcion) VALUES (%s, %s)", 
                                   ("Tecnología", "Artículos electrónicos, computadores y accesorios"))
        cat_mod_id = execute_query("INSERT INTO TCategoria (cNombre, cDescripcion) VALUES (%s, %s)", 
                                   ("Moda", "Prendas de vestir, calzado y accesorios de moda"))
        cat_hog_id = execute_query("INSERT INTO TCategoria (cNombre, cDescripcion) VALUES (%s, %s)", 
                                   ("Hogar", "Decoración, muebles y utensilios de cocina"))
        cat_dep_id = execute_query("INSERT INTO TCategoria (cNombre, cDescripcion) VALUES (%s, %s)", 
                                   ("Deportes", "Equipos deportivos, ropa deportiva y fitness"))
        cat_ali_id = execute_query("INSERT INTO TCategoria (cNombre, cDescripcion) VALUES (%s, %s)", 
                                   ("Alimentos", "Comestibles, bebidas y despensa"))
        
        # 7. TUsuarioCliente
        print("-> Insertando Usuarios Clientes...")
        cliente_pass = generate_password_hash("client123")
        c1_id = execute_query("INSERT INTO TUsuarioCliente (cNombre, cApellido, cEmail, cPasswordHash, cTelefono) VALUES (%s, %s, %s, %s, %s)", 
                              ("Juan", "Pérez", "juan.perez@gmail.com", cliente_pass, "3151234567"))
        c2_id = execute_query("INSERT INTO TUsuarioCliente (cNombre, cApellido, cEmail, cPasswordHash, cTelefono) VALUES (%s, %s, %s, %s, %s)", 
                              ("Ana", "Gómez", "ana.gomez@hotmail.com", cliente_pass, "3209876543"))
        
        # 8. TDireccionCliente
        print("-> Insertando Direcciones de Clientes...")
        execute_query("INSERT INTO TDireccionCliente (nClienteFK, nDireccionFK) VALUES (%s, %s)", (c1_id, dir1_id))
        execute_query("INSERT INTO TDireccionCliente (nClienteFK, nDireccionFK) VALUES (%s, %s)", (c2_id, dir4_id))
        
        # 9. TTiendas
        print("-> Insertando Tiendas...")
        t1_id = execute_query("INSERT INTO TTiendas (cNombre, cDescripcion, nDireccionFK) VALUES (%s, %s, %s)", 
                              ("SmartTech", "Tu tienda de tecnología de confianza", dir2_id))
        t2_id = execute_query("INSERT INTO TTiendas (cNombre, cDescripcion, nDireccionFK) VALUES (%s, %s, %s)", 
                              ("Boutique Chic", "Moda urbana al mejor precio", dir3_id))
        
        # 10. TProductos
        print("-> Insertando Productos...")
        execute_query("INSERT INTO TProductos (cNombre, cDescripcion, nPrecio, nStock, nCategoriaFK, nTiendaFK) VALUES (%s, %s, %s, %s, %s, %s)", 
                      ("Mouse Inalámbrico", "Mouse óptico ergonómico 2.4GHz", 45000.00, 50, cat_tec_id, t1_id))
        execute_query("INSERT INTO TProductos (cNombre, cDescripcion, nPrecio, nStock, nCategoriaFK, nTiendaFK) VALUES (%s, %s, %s, %s, %s, %s)", 
                      ("Teclado Mecánico", "Teclado RGB con switches azules", 150000.00, 25, cat_tec_id, t1_id))
        execute_query("INSERT INTO TProductos (cNombre, cDescripcion, nPrecio, nStock, nCategoriaFK, nTiendaFK) VALUES (%s, %s, %s, %s, %s, %s)", 
                      ("Camiseta Algodón", "Camiseta básica 100% algodón unisex", 35000.00, 100, cat_mod_id, t2_id))
        execute_query("INSERT INTO TProductos (cNombre, cDescripcion, nPrecio, nStock, nCategoriaFK, nTiendaFK) VALUES (%s, %s, %s, %s, %s, %s)", 
                      ("Jeans Clásicos", "Jeans de mezclilla corte recto azul", 85000.00, 40, cat_mod_id, t2_id))
        
        # 11. TTrabajador
        print("-> Insertando Trabajadores...")
        worker_pass = generate_password_hash("worker123")
        w1_id = execute_query("INSERT INTO TTrabajador (cNombre, cApellido, cEmail, cPasswordHash, nRolFK) VALUES (%s, %s, %s, %s, %s)", 
                              ("Carlos", "Sánchez", "carlos.sanchez@gmail.com", worker_pass, role_ids["TiendaAdmin"]))
        w2_id = execute_query("INSERT INTO TTrabajador (cNombre, cApellido, cEmail, cPasswordHash, nRolFK) VALUES (%s, %s, %s, %s, %s)", 
                              ("María", "Rodríguez", "maria.rodriguez@gmail.com", worker_pass, role_ids["Trabajador"]))
        w3_id = execute_query("INSERT INTO TTrabajador (cNombre, cApellido, cEmail, cPasswordHash, nRolFK) VALUES (%s, %s, %s, %s, %s)", 
                              ("Luis", "Martínez", "luis.martinez@gmail.com", worker_pass, role_ids["TiendaAdmin"]))
        
        # 12. TTrabajadorTienda
        print("-> Insertando Trabajadores en Tiendas...")
        execute_query("INSERT INTO TTrabajadorTienda (nTrabajadorFK, nTiendaFK) VALUES (%s, %s)", (w1_id, t1_id))
        execute_query("INSERT INTO TTrabajadorTienda (nTrabajadorFK, nTiendaFK) VALUES (%s, %s)", (w2_id, t1_id))
        execute_query("INSERT INTO TTrabajadorTienda (nTrabajadorFK, nTiendaFK) VALUES (%s, %s)", (w3_id, t2_id))
        
        # 13. TUsuarioAdmin
        print("-> Insertando Usuarios Administradores (Desktop)...")
        admin_pass = generate_password_hash("admin123")
        adm1_id = execute_query("INSERT INTO TUsuarioAdmin (cNombre, cEmail, cPasswordHash) VALUES (%s, %s, %s)", 
                                ("Administrador Principal", "admin@mercadoshop.com", admin_pass))
        adm2_id = execute_query("INSERT INTO TUsuarioAdmin (cNombre, cEmail, cPasswordHash) VALUES (%s, %s, %s)", 
                                ("Cristian Ramos", "cristian.admin@mercadoshop.com", admin_pass))
        
        # 14. TTiendaAdmin
        print("-> Insertando Relación de Tienda y Admin...")
        execute_query("INSERT INTO TTiendaAdmin (nAdminFK, nTiendaFK) VALUES (%s, %s)", (adm1_id, t1_id))
        execute_query("INSERT INTO TTiendaAdmin (nAdminFK, nTiendaFK) VALUES (%s, %s)", (adm1_id, t2_id))
        
        print("✅ Base de datos poblada exitosamente.")
        
    except Exception as e:
        print(f"❌ Error al poblar la base de datos: {e}")
        sys.exit(1)

if __name__ == "__main__":
    seed_database()
