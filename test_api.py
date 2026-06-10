import urllib.request
import json
import time
import subprocess
import sys

def make_request(method, path, data=None):
    url = f"http://localhost:5000/{path.lstrip('/')}"
    req_data = json.dumps(data).encode('utf-8') if data else None
    req = urllib.request.Request(url, data=req_data, method=method)
    req.add_header('Content-Type', 'application/json')
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read().decode('utf-8'))
    except Exception as e:
        print(f"Error en {method} {path}: {e}")
        return None

def test_api():
    print("🚀 Iniciando pruebas de verificación API...")
    
    # 1. Arrancar API en segundo plano
    print("-> Levantando servidor API...")
    api_proc = subprocess.Popen(["venv/bin/python3", "api/main.py"])
    time.sleep(2) # Esperar a que inicie
    
    try:
        # 2. Probar Login de Administrador
        print("-> Probando POST /login (Admin)...")
        login_res = make_request("POST", "login", {
            "email": "admin@mercadoshop.com",
            "password": "admin123",
            "role_type": "admin"
        })
        print("Resultado Login:", json.dumps(login_res, indent=2))
        assert login_res and login_res.get("success") == True, "Prueba de Login fallida"
        
        # 3. Probar obtener tiendas
        print("\n-> Probando GET /tiendas...")
        tiendas_res = make_request("GET", "tiendas")
        print(f"Número de tiendas encontradas: {len(tiendas_res)}")
        assert isinstance(tiendas_res, list) and len(tiendas_res) > 0, "Prueba de Tiendas fallida"
        
        # 4. Probar obtener productos
        print("\n-> Probando GET /productos...")
        productos_res = make_request("GET", "productos")
        print(f"Número de productos encontrados: {len(productos_res)}")
        assert isinstance(productos_res, list) and len(productos_res) > 0, "Prueba de Productos fallida"
        
        print("\n✅ ¡Todas las pruebas de la API pasaron con éxito!")
        sys.exit(0)
        
    except AssertionError as ae:
        print(f"\n❌ Error de validación: {ae}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        sys.exit(1)
    finally:
        print("\n-> Cerrando servidor API...")
        api_proc.terminate()
        api_proc.wait()

if __name__ == "__main__":
    test_api()
