import sys
import os
from http.server import HTTPServer

# Permitir importaciones del directorio raíz
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api.views.response_view import APIRequestHandler

def run(port=5000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, APIRequestHandler)
    print(f"🚀 Servidor API Local iniciado en http://localhost:{port}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Deteniendo servidor API...")
        httpd.server_close()

if __name__ == '__main__':
    run()
