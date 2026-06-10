import http.server
import socketserver
import os

PORT = 8080
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Asegurar que sirva los archivos estáticos desde el directorio donde se ubica el script
        super().__init__(*args, directory=DIRECTORY, **kwargs)

def run():
    # Permitir la reutilización del puerto inmediatamente después de cerrarlo
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print(f"🌐 Servidor Web iniciado en http://localhost:{PORT}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Deteniendo servidor web...")
            httpd.server_close()

if __name__ == '__main__':
    run()
