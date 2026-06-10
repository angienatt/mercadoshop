from tkinter import messagebox
from desktop.models.api_client import APIClient
from desktop.services.session_service import SessionService
from desktop.views.login_view import LoginView
from desktop.views.main_view import MainView

class AppController:
    def __init__(self, root):
        self.root = root
        self.current_view = None
        self.show_login()

    def show_login(self):
        """Muestra la ventana de login."""
        self.clear_current_view()
        # Inicializa la vista de Login pasándole el callback de autenticación
        self.current_view = LoginView(self.root, self.authenticate)

    def show_main(self):
        """Muestra el panel de administración principal."""
        self.clear_current_view()
        # Inicializa la vista Principal pasándole el callback de logout
        self.current_view = MainView(self.root, self.show_login)

    def authenticate(self, email, password, role_type):
        """Realiza el intento de login contra el servidor API REST."""
        payload = {
            "email": email,
            "password": password,
            "role_type": role_type
        }
        
        response = APIClient.post("login", payload)
        
        if response.get("success"):
            # Guardar el token en el cliente API y en la sesión local
            token = response.get("token")
            user_data = response.get("user")
            
            APIClient.set_token(token)
            SessionService.start_session(user_data, token)
            
            # Cambiar a la ventana principal
            self.show_main()
            return True
        else:
            messagebox.showerror("Error de Autenticación", response.get("message", "Credenciales incorrectas."))
            return False

    def clear_current_view(self):
        """Destruye todos los widgets en el contenedor principal para pintar una nueva pantalla."""
        for widget in self.root.winfo_children():
            widget.destroy()
        self.current_view = None
