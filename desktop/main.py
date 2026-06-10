import tkinter as tk
import sys
import os

# Permitir importaciones desde el directorio raíz
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from desktop.controllers.app_controller import AppController

def main():
    root = tk.Tk()
    root.title("MercadoShop - Administrador")
    
    # Crear e iniciar el controlador principal de la aplicación
    AppController(root)
    
    root.mainloop()

if __name__ == "__main__":
    main()
