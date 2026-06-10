import tkinter as tk
from tkinter import ttk, messagebox

class LoginView:
    def __init__(self, root, on_login_callback):
        self.root = root
        self.on_login_callback = on_login_callback
        
        self.root.title("MercadoShop - Administrador Login")
        self.root.resizable(True, True)
        
        # Iniciar maximizado en lugar de pantalla completa
        w = self.root.winfo_screenwidth()
        h = self.root.winfo_screenheight()
        self.root.geometry(f"{w}x{h}+0+0")
        try:
            self.root.wm_state('zoomed')
        except:
            pass
        
        self.root.configure(bg="#1e1e2e")

        # Aplicar estilos
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Frame Principal (Centrado en pantalla)
        self.main_frame = tk.Frame(self.root, bg="#1e1e2e")
        self.main_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Título
        self.lbl_title = tk.Label(self.main_frame, text="MercadoShop", font=("Helvetica", 24, "bold"), fg="#89b4fa", bg="#1e1e2e")
        self.lbl_title.pack(pady=(20, 10))
        
        self.lbl_subtitle = tk.Label(self.main_frame, text="Panel de Administración", font=("Helvetica", 12), fg="#a6adc8", bg="#1e1e2e")
        self.lbl_subtitle.pack(pady=(0, 30))

        # Email Entry
        self.lbl_email = tk.Label(self.main_frame, text="Correo Electrónico:", font=("Helvetica", 10, "bold"), fg="#cdd6f4", bg="#1e1e2e")
        self.lbl_email.pack(anchor="w", pady=(10, 5))
        
        self.ent_email = tk.Entry(self.main_frame, font=("Helvetica", 12), bg="#313244", fg="#cdd6f4", insertbackground="white", bd=0, highlightthickness=1, highlightcolor="#89b4fa", highlightbackground="#45475a")
        self.ent_email.pack(fill="x", ipady=8)
        self.ent_email.insert(0, "admin@mercadoshop.com") # Default para facilitar pruebas

        # Password Entry
        self.lbl_password = tk.Label(self.main_frame, text="Contraseña:", font=("Helvetica", 10, "bold"), fg="#cdd6f4", bg="#1e1e2e")
        self.lbl_password.pack(anchor="w", pady=(15, 5))
        
        self.ent_password = tk.Entry(self.main_frame, show="*", font=("Helvetica", 12), bg="#313244", fg="#cdd6f4", insertbackground="white", bd=0, highlightthickness=1, highlightcolor="#89b4fa", highlightbackground="#45475a")
        self.ent_password.pack(fill="x", ipady=8)
        self.ent_password.insert(0, "admin123") # Default para facilitar pruebas

        # Botón Ingresar
        self.btn_login = tk.Button(self.main_frame, text="Iniciar Sesión", font=("Helvetica", 12, "bold"), bg="#89b4fa", fg="#1e1e2e", activebackground="#b4befe", activeforeground="#1e1e2e", bd=0, cursor="hand2", command=self.handle_login)
        self.btn_login.pack(fill="x", ipady=10, pady=(35, 0))

    def handle_login(self):
        email = self.ent_email.get().strip()
        password = self.ent_password.get().strip()
        role_type = "admin"

        if not email or not password:
            messagebox.showerror("Error", "Por favor completa todos los campos.")
            return

        self.btn_login.configure(state="disabled", text="Autenticando...")
        self.root.update()
        
        success = self.on_login_callback(email, password, role_type)
        
        if not success:
            self.btn_login.configure(state="normal", text="Iniciar Sesión")
