import threading
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from desktop.models.api_client import APIClient
from desktop.services.session_service import SessionService

class MainView:
    def __init__(self, root, on_logout_callback):
        self.root = root
        self.on_logout_callback = on_logout_callback
        
        self.root.title("MercadoShop - Panel de Administración")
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
        
        # Guardar datos cargados en memoria
        self.municipios_list = []
        self.departamentos_list = []
        self.tiendas_list = []
        self.roles_list = []
        self.categorias_list = []
        self.estados_list = []
        self.productos_list = []

        # Barra Superior
        self.header_frame = tk.Frame(self.root, bg="#11111b", height=60)
        self.header_frame.pack(fill="x", side="top")
        self.header_frame.pack_propagate(False)

        self.lbl_welcome = tk.Label(self.header_frame, text=f"Bienvenido, {SessionService.get_name()} ({SessionService.get_role()})", 
                                    font=("Helvetica", 12, "bold"), fg="#cdd6f4", bg="#11111b")
        self.lbl_welcome.pack(side="left", padx=20, pady=15)

        self.btn_logout = tk.Button(self.header_frame, text="Cerrar Sesión", font=("Helvetica", 10, "bold"), 
                                    bg="#f38ba8", fg="#11111b", activebackground="#f38ba8", cursor="hand2", bd=0, 
                                    command=self.handle_logout)
        self.btn_logout.pack(side="right", padx=20, pady=15)

        # Contenedor de Pestañas
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Barra inferior de estado
        self.status_label = tk.Label(self.root, text="", font=("Helvetica", 10), fg="#cdd6f4", bg="#11111b", anchor="w")
        self.status_label.pack(fill="x", side="bottom")

        # Crear Pestañas
        self.tab_dashboard = ttk.Frame(self.notebook)
        self.tab_tiendas = ttk.Frame(self.notebook)
        self.tab_trabajadores = ttk.Frame(self.notebook)
        self.tab_roles = ttk.Frame(self.notebook)
        self.tab_categorias = ttk.Frame(self.notebook)
        self.tab_productos = ttk.Frame(self.notebook)
        self.tab_pedidos = ttk.Frame(self.notebook)
        self.tab_estados = ttk.Frame(self.notebook)
        self.tab_pqrs = ttk.Frame(self.notebook)
        self.tab_admins = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_dashboard, text="📊 Dashboard")
        self.notebook.add(self.tab_tiendas, text="🏪 Tiendas")
        self.notebook.add(self.tab_trabajadores, text="👥 Trabajadores")
        self.notebook.add(self.tab_roles, text="🔑 Roles")
        self.notebook.add(self.tab_categorias, text="🏷️ Categorías")
        self.notebook.add(self.tab_productos, text="📦 Productos")
        self.notebook.add(self.tab_pedidos, text="🛒 Pedidos")
        self.notebook.add(self.tab_estados, text="⚙️ Estados Pedido")
        self.notebook.add(self.tab_pqrs, text="💬 PQRS")
        self.notebook.add(self.tab_admins, text="🛡️ Admins")

        # Configurar cada pestaña
        self._setup_dashboard()
        self._setup_tiendas()
        self._setup_trabajadores()
        self._setup_roles()
        self._setup_categorias()
        self._setup_productos()
        self._setup_pedidos()
        self._setup_estados()
        self._setup_pqrs()
        self._setup_admins()

        # Cargar datos auxiliares iniciales y cargar el dashboard inicial
        self.loaded_tabs = set()
        self.load_auxiliary_data()
        self.refresh_dashboard()
        self.loaded_tabs.add(0)

        # Enlazar evento de cambio de pestaña para refrescar datos
        self.notebook.bind("<<NotebookTabChanged>>", self.on_tab_changed)

    def handle_logout(self):
        SessionService.end_session()
        APIClient.clear_token()
        self.on_logout_callback()

    def set_status(self, message, error=False):
        self.status_label.configure(text=message, fg="#f38ba8" if error else "#cdd6f4")

    def clear_status(self):
        self.status_label.configure(text="")

    def run_async(self, target, callback=None, error_callback=None, status_message="Cargando..."):
        self.set_status(status_message)
        def worker():
            try:
                result = target()
                if callback:
                    self.root.after(0, lambda: callback(result))
            except Exception as e:
                if error_callback:
                    self.root.after(0, lambda: error_callback(e))
                else:
                    self.root.after(0, lambda: self.set_status(str(e), error=True))
            finally:
                self.root.after(0, self.clear_status)
        threading.Thread(target=worker, daemon=True).start()

    def load_auxiliary_data(self):
        """Carga datos que se usan en combos y referencias."""
        def work():
            return {
                'departamentos': APIClient.get("departamentos") or [],
                'municipios': APIClient.get("municipios") or [],
                'roles': APIClient.get("roles") or [],
                'categorias': APIClient.get("categorias") or [],
                'estados': APIClient.get("estados") or [],
                'tiendas': APIClient.get("tiendas") or []
            }

        def on_done(data):
            self.departamentos_list = data['departamentos']
            self.municipios_list = data['municipios']
            self.roles_list = data['roles']
            self.categorias_list = data['categorias']
            self.estados_list = data['estados']
            self.tiendas_list = data['tiendas']

        self.run_async(work, on_done, lambda e: print(f"Error cargando datos de referencia: {e}"), "Cargando datos de referencia...")

    def on_tab_changed(self, event):
        """Refresca la pestaña seleccionada."""
        selected_tab = self.notebook.index(self.notebook.select())

        if selected_tab == 0:
            self.refresh_dashboard()
        elif selected_tab == 1:
            self.refresh_tiendas()
        elif selected_tab == 2:
            self.refresh_trabajadores()
        elif selected_tab == 3:
            self.refresh_roles()
        elif selected_tab == 4:
            self.refresh_categorias()
        elif selected_tab == 5:
            self.refresh_productos()
        elif selected_tab == 6:
            self.refresh_pedidos()
        elif selected_tab == 7:
            self.refresh_estados()
        elif selected_tab == 8:
            self.refresh_pqrs()
        elif selected_tab == 9:
            self.refresh_admins()

    # ==========================================
    # 1. MODULE: DASHBOARD
    # ==========================================
    def _setup_dashboard(self):
        self.dash_frame = tk.Frame(self.tab_dashboard, bg="#1e1e2e")
        self.dash_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        lbl_dash_title = tk.Label(self.dash_frame, text="Métricas del Marketplace", font=("Helvetica", 18, "bold"), fg="#cdd6f4", bg="#1e1e2e")
        lbl_dash_title.pack(anchor="w", pady=(0, 20))

        # Contenedor de Tarjetas
        self.cards_frame = tk.Frame(self.dash_frame, bg="#1e1e2e")
        self.cards_frame.pack(fill="x", pady=10)

        self.card_tiendas = self._create_card(self.cards_frame, "Tiendas registradas", "0", "#89b4fa", 0)
        self.card_productos = self._create_card(self.cards_frame, "Productos en catálogo", "0", "#a6e3a1", 1)
        self.card_pedidos = self._create_card(self.cards_frame, "Pedidos realizados", "0", "#f9e2af", 2)
        self.card_pqrs = self._create_card(self.cards_frame, "Casos PQRS abiertos", "0", "#f38ba8", 3)

    def _create_card(self, parent, title, value, color, col):
        card = tk.Frame(parent, bg="#313244", highlightthickness=1, highlightbackground=color, width=220, height=130)
        card.grid(row=0, column=col, padx=15, pady=10)
        card.pack_propagate(False)

        lbl_title = tk.Label(card, text=title, font=("Helvetica", 11, "bold"), fg="#a6adc8", bg="#313244", wraplength=200)
        lbl_title.pack(pady=(15, 5))

        lbl_val = tk.Label(card, text=value, font=("Helvetica", 24, "bold"), fg=color, bg="#313244")
        lbl_val.pack(pady=5)
        return lbl_val

    def refresh_dashboard(self):
        def work():
            return {
                'tiendas': APIClient.get("tiendas") or [],
                'productos': APIClient.get("productos") or [],
                'pedidos': APIClient.get("pedidos") or [],
                'pqrs': APIClient.get("pqrs") or []
            }

        def on_done(data):
            pqrs_abiertas = [p for p in data['pqrs'] if p.get('cEstado') != 'Cerrado']
            self.card_tiendas.configure(text=str(len(data['tiendas'])))
            self.card_productos.configure(text=str(len(data['productos'])))
            self.card_pedidos.configure(text=str(len(data['pedidos'])))
            self.card_pqrs.configure(text=str(len(pqrs_abiertas)))

        self.run_async(work, on_done, lambda e: None, "Cargando dashboard...")

    # ==========================================
    # 2. MODULE: GESTIÓN DE TIENDAS
    # ==========================================
    def _setup_tiendas(self):
        # Frame de botones
        btn_frame = tk.Frame(self.tab_tiendas)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="➕ Agregar Tienda", bg="#a6e3a1", fg="black", font=("Helvetica", 9, "bold"), command=self.add_tienda).pack(side="left", padx=5)
        tk.Button(btn_frame, text="✏️ Editar", bg="#89b4fa", fg="black", command=self.edit_tienda).pack(side="left", padx=5)
        tk.Button(btn_frame, text="❌ Eliminar", bg="#f38ba8", fg="black", command=self.delete_tienda).pack(side="left", padx=5)

        # Tabla
        self.tree_tiendas = ttk.Treeview(self.tab_tiendas, columns=("id", "nombre", "descripcion", "direccion", "municipio"), show="headings")
        self.tree_tiendas.heading("id", text="ID")
        self.tree_tiendas.heading("nombre", text="Nombre")
        self.tree_tiendas.heading("descripcion", text="Descripción")
        self.tree_tiendas.heading("direccion", text="Dirección")
        self.tree_tiendas.heading("municipio", text="Municipio")
        
        self.tree_tiendas.column("id", width=50)
        self.tree_tiendas.column("nombre", width=150)
        self.tree_tiendas.column("descripcion", width=250)
        self.tree_tiendas.column("direccion", width=200)
        self.tree_tiendas.column("municipio", width=150)
        
        self.tree_tiendas.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_tiendas(self):
        def work():
            return APIClient.get("tiendas") or []

        def on_done(data):
            self.tree_tiendas.delete(*self.tree_tiendas.get_children())
            for t in data:
                dir_str = f"{t.get('cViaPrincipal', '')} {t.get('cNumero', '')} ({t.get('cDetalle', '')})"
                self.tree_tiendas.insert("", "end", values=(
                    t.get('nTiendaID'), t.get('cNombre'), t.get('cDescripcion'), dir_str, t.get('cMunicipioNombre')
                ))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando tiendas...")

    def add_tienda(self):
        self.open_tienda_dialog()

    def edit_tienda(self):
        sel = self.tree_tiendas.selection()
        if not sel:
            messagebox.showwarning("Atención", "Seleccione una tienda para editar.")
            return
        tienda_id = self.tree_tiendas.item(sel[0])['values'][0]
        tienda_data = APIClient.get(f"tiendas/{tienda_id}")
        self.open_tienda_dialog(tienda_data)

    def open_tienda_dialog(self, edit_data=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Formulario de Tienda")
        dialog.geometry("400x500")
        dialog.transient(self.root)
        dialog.grab_set()

        # Inputs
        tk.Label(dialog, text="Nombre:").pack(pady=5)
        ent_nombre = tk.Entry(dialog, width=40)
        ent_nombre.pack()
        if edit_data: ent_nombre.insert(0, edit_data.get('cNombre', ''))

        tk.Label(dialog, text="Descripción:").pack(pady=5)
        txt_desc = tk.Text(dialog, width=40, height=4)
        txt_desc.pack()
        if edit_data: txt_desc.insert("1.0", edit_data.get('cDescripcion', ''))

        # Dirección
        tk.Label(dialog, text="Vía Principal:").pack(pady=5)
        ent_via = tk.Entry(dialog, width=40)
        ent_via.pack()
        if edit_data: ent_via.insert(0, edit_data.get('cViaPrincipal', ''))

        tk.Label(dialog, text="Número:").pack(pady=5)
        ent_num = tk.Entry(dialog, width=40)
        ent_num.pack()
        if edit_data: ent_num.insert(0, edit_data.get('cNumero', ''))

        tk.Label(dialog, text="Detalle de dirección:").pack(pady=5)
        ent_det = tk.Entry(dialog, width=40)
        ent_det.pack()
        if edit_data: ent_det.insert(0, edit_data.get('cDetalle', ''))

        tk.Label(dialog, text="Municipio:").pack(pady=5)
        cmb_mun = ttk.Combobox(dialog, state="readonly", width=37)
        cmb_mun.pack()
        
        mun_names = [f"{m['cNombre']} ({m['nMunicipioID']})" for m in self.municipios_list]
        cmb_mun['values'] = mun_names
        
        if edit_data and edit_data.get('nMunicipioFK'):
            for item in mun_names:
                if f"({edit_data['nMunicipioFK']})" in item:
                    cmb_mun.set(item)
                    break
        elif mun_names:
            cmb_mun.set(mun_names[0])

        def save():
            name = ent_nombre.get().strip()
            desc = txt_desc.get("1.0", tk.END).strip()
            via = ent_via.get().strip()
            num = ent_num.get().strip()
            det = ent_det.get().strip()
            
            mun_str = cmb_mun.get()
            if not mun_str:
                messagebox.showerror("Error", "Debe seleccionar un municipio.")
                return
            mun_id = int(mun_str.split("(")[-1].replace(")", ""))

            payload = {
                "cNombre": name,
                "cDescripcion": desc,
                "cViaPrincipal": via,
                "cNumero": num,
                "cDetalle": det,
                "nMunicipioFK": mun_id
            }

            if edit_data:
                res = APIClient.put(f"tiendas/{edit_data['nTiendaID']}", payload)
            else:
                res = APIClient.post("tiendas", payload)

            if res.get('success'):
                messagebox.showinfo("Éxito", res.get('message', 'Operación exitosa'))
                dialog.destroy()
                self.refresh_tiendas()
            else:
                messagebox.showerror("Error", res.get('message', 'Error en la petición'))

        tk.Button(dialog, text="Guardar", command=save, bg="#a6e3a1", fg="black").pack(pady=20)

    def delete_tienda(self):
        sel = self.tree_tiendas.selection()
        if not sel:
            messagebox.showwarning("Atención", "Seleccione una tienda para eliminar.")
            return
        tienda_id = self.tree_tiendas.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Está seguro de eliminar esta tienda?"):
            res = APIClient.delete(f"tiendas/{tienda_id}")
            if res.get('success'):
                self.refresh_tiendas()
            else:
                messagebox.showerror("Error", res.get('message'))

    # ==========================================
    # 3. MODULE: GESTIÓN DE TRABAJADORES
    # ==========================================
    def _setup_trabajadores(self):
        btn_frame = tk.Frame(self.tab_trabajadores)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="➕ Agregar Trabajador", command=self.add_trabajador, bg="#a6e3a1", fg="black").pack(side="left", padx=5)
        tk.Button(btn_frame, text="✏️ Editar", command=self.edit_trabajador).pack(side="left", padx=5)
        tk.Button(btn_frame, text="❌ Eliminar", command=self.delete_trabajador, bg="#f38ba8", fg="black").pack(side="left", padx=5)

        self.tree_trabajadores = ttk.Treeview(self.tab_trabajadores, columns=("id", "nombre", "email", "rol", "tienda"), show="headings")
        self.tree_trabajadores.heading("id", text="ID")
        self.tree_trabajadores.heading("nombre", text="Nombre")
        self.tree_trabajadores.heading("email", text="Email")
        self.tree_trabajadores.heading("rol", text="Rol")
        self.tree_trabajadores.heading("tienda", text="Tienda Asignada")
        
        self.tree_trabajadores.column("id", width=50)
        self.tree_trabajadores.column("nombre", width=200)
        self.tree_trabajadores.column("email", width=250)
        self.tree_trabajadores.column("rol", width=150)
        self.tree_trabajadores.column("tienda", width=180)
        
        self.tree_trabajadores.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_trabajadores(self):
        def work():
            return APIClient.get("trabajadores") or []

        def on_done(data):
            self.tree_trabajadores.delete(*self.tree_trabajadores.get_children())
            for t in data:
                tienda_str = t['tienda']['cTiendaNombre'] if t.get('tienda') else 'Sin asignar'
                self.tree_trabajadores.insert("", "end", values=(
                    t.get('nTrabajadorID'), f"{t.get('cNombre')} {t.get('cApellido')}", t.get('cEmail'), t.get('cRolNombre'), tienda_str
                ))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando trabajadores...")

    def add_trabajador(self):
        self.open_trabajador_dialog()

    def edit_trabajador(self):
        sel = self.tree_trabajadores.selection()
        if not sel:
            messagebox.showwarning("Atención", "Seleccione un trabajador para editar.")
            return
        t_id = self.tree_trabajadores.item(sel[0])['values'][0]
        t_data = APIClient.get(f"trabajador/{t_id}")
        self.open_trabajador_dialog(t_data.get('data') if t_data.get('success') else None)

    def open_trabajador_dialog(self, edit_data=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Formulario de Trabajador")
        dialog.geometry("400x500")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Nombre:").pack(pady=5)
        ent_nombre = tk.Entry(dialog, width=40)
        ent_nombre.pack()
        if edit_data: ent_nombre.insert(0, edit_data.get('cNombre', ''))

        tk.Label(dialog, text="Apellido:").pack(pady=5)
        ent_ape = tk.Entry(dialog, width=40)
        ent_ape.pack()
        if edit_data: ent_ape.insert(0, edit_data.get('cApellido', ''))

        tk.Label(dialog, text="Email:").pack(pady=5)
        ent_email = tk.Entry(dialog, width=40)
        ent_email.pack()
        if edit_data: ent_email.insert(0, edit_data.get('cEmail', ''))

        tk.Label(dialog, text="Contraseña (dejar en blanco para conservar):" if edit_data else "Contraseña:").pack(pady=5)
        ent_pass = tk.Entry(dialog, width=40, show="*")
        ent_pass.pack()

        # Rol
        tk.Label(dialog, text="Rol:").pack(pady=5)
        cmb_rol = ttk.Combobox(dialog, state="readonly", width=37)
        cmb_rol.pack()
        roles_val = [f"{r['cNombre']} ({r['nRolID']})" for r in self.roles_list]
        cmb_rol['values'] = roles_val
        if edit_data and edit_data.get('nRolFK'):
            for item in roles_val:
                if f"({edit_data['nRolFK']})" in item:
                    cmb_rol.set(item)
                    break
        elif roles_val:
            cmb_rol.set(roles_val[0])

        # Tienda
        tk.Label(dialog, text="Tienda (Opcional):").pack(pady=5)
        cmb_tienda = ttk.Combobox(dialog, state="readonly", width=37)
        cmb_tienda.pack()
        tiendas_val = ["Ninguna"] + [f"{t['cNombre']} ({t['nTiendaID']})" for t in self.tiendas_list]
        cmb_tienda['values'] = tiendas_val
        cmb_tienda.set("Ninguna")
        
        if edit_data and edit_data.get('tienda'):
            for item in tiendas_val:
                if f"({edit_data['tienda']['nTiendaFK']})" in item:
                    cmb_tienda.set(item)
                    break

        def save():
            pwd = ent_pass.get().strip()
            if not edit_data and not pwd:
                messagebox.showerror("Error", "La contraseña es obligatoria.")
                return

            role_str = cmb_rol.get()
            if not role_str:
                messagebox.showerror("Error", "Debe elegir un rol.")
                return
            rol_id = int(role_str.split("(")[-1].replace(")", ""))

            tienda_str = cmb_tienda.get()
            tienda_id = None
            if tienda_str and tienda_str != "Ninguna":
                tienda_id = int(tienda_str.split("(")[-1].replace(")", ""))

            payload = {
                "cNombre": ent_nombre.get().strip(),
                "cApellido": ent_ape.get().strip(),
                "cEmail": ent_email.get().strip(),
                "nRolFK": rol_id,
                "nTiendaFK": tienda_id
            }
            if pwd:
                payload["cPassword"] = pwd

            if edit_data:
                res = APIClient.put(f"trabajadores/{edit_data['nTrabajadorID']}", payload)
            else:
                res = APIClient.post("trabajadores", payload)

            if res.get('success'):
                dialog.destroy()
                self.refresh_trabajadores()
            else:
                messagebox.showerror("Error", res.get('message'))

        tk.Button(dialog, text="Guardar", command=save, bg="#a6e3a1", fg="black").pack(pady=20)

    def delete_trabajador(self):
        sel = self.tree_trabajadores.selection()
        if not sel:
            messagebox.showwarning("Atención", "Seleccione un trabajador.")
            return
        t_id = self.tree_trabajadores.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Deseas eliminar este trabajador?"):
            res = APIClient.delete(f"trabajadores/{t_id}")
            if res.get('success'):
                self.refresh_trabajadores()
            else:
                messagebox.showerror("Error", res.get('message'))

    # ==========================================
    # 4. MODULE: GESTIÓN DE ROLES
    # ==========================================
    def _setup_roles(self):
        btn_frame = tk.Frame(self.tab_roles)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="➕ Agregar Rol", command=self.add_rol, bg="#a6e3a1", fg="black").pack(side="left", padx=5)
        tk.Button(btn_frame, text="✏️ Editar", command=self.edit_rol).pack(side="left", padx=5)
        tk.Button(btn_frame, text="❌ Eliminar", command=self.delete_rol, bg="#f38ba8", fg="black").pack(side="left", padx=5)

        self.tree_roles = ttk.Treeview(self.tab_roles, columns=("id", "nombre"), show="headings")
        self.tree_roles.heading("id", text="ID")
        self.tree_roles.heading("nombre", text="Nombre del Rol")
        self.tree_roles.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_roles(self):
        def work():
            return APIClient.get("roles") or []

        def on_done(data):
            self.tree_roles.delete(*self.tree_roles.get_children())
            for r in data:
                self.tree_roles.insert("", "end", values=(r.get('nRolID'), r.get('cNombre')))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando roles...")

    def add_rol(self):
        name = simpledialog.askstring("Nuevo Rol", "Ingrese el nombre del rol:")
        if name:
            res = APIClient.post("roles", {"cNombre": name.strip()})
            if res.get('success'):
                self.refresh_roles()
            else:
                messagebox.showerror("Error", res.get('message'))

    def edit_rol(self):
        sel = self.tree_roles.selection()
        if not sel: return
        item = self.tree_roles.item(sel[0])['values']
        name = simpledialog.askstring("Editar Rol", "Modifique el nombre del rol:", initialvalue=item[1])
        if name:
            res = APIClient.put(f"roles/{item[0]}", {"cNombre": name.strip()})
            if res.get('success'):
                self.refresh_roles()
            else:
                messagebox.showerror("Error", res.get('message'))

    def delete_rol(self):
        sel = self.tree_roles.selection()
        if not sel: return
        rol_id = self.tree_roles.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Eliminar este rol?"):
            res = APIClient.delete(f"roles/{rol_id}")
            if res.get('success'):
                self.refresh_roles()
            else:
                messagebox.showerror("Error", res.get('message'))

    # ==========================================
    # 5. MODULE: GESTIÓN DE CATEGORÍAS
    # ==========================================
    def _setup_categorias(self):
        btn_frame = tk.Frame(self.tab_categorias)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="➕ Agregar Categoría", command=self.add_categoria, bg="#a6e3a1", fg="black").pack(side="left", padx=5)
        tk.Button(btn_frame, text="✏️ Editar", command=self.edit_categoria).pack(side="left", padx=5)
        tk.Button(btn_frame, text="❌ Eliminar", command=self.delete_categoria, bg="#f38ba8", fg="black").pack(side="left", padx=5)

        self.tree_categorias = ttk.Treeview(self.tab_categorias, columns=("id", "nombre", "descripcion"), show="headings")
        self.tree_categorias.heading("id", text="ID")
        self.tree_categorias.heading("nombre", text="Categoría")
        self.tree_categorias.heading("descripcion", text="Descripción")
        self.tree_categorias.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_categorias(self):
        def work():
            return APIClient.get("categorias") or []

        def on_done(data):
            self.tree_categorias.delete(*self.tree_categorias.get_children())
            for c in data:
                self.tree_categorias.insert("", "end", values=(c.get('nCategoriaID'), c.get('cNombre'), c.get('cDescripcion')))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando categorías...")

    def add_categoria(self):
        self.open_categoria_dialog()

    def edit_categoria(self):
        sel = self.tree_categorias.selection()
        if not sel: return
        item = self.tree_categorias.item(sel[0])['values']
        self.open_categoria_dialog({"nCategoriaID": item[0], "cNombre": item[1], "cDescripcion": item[2]})

    def open_categoria_dialog(self, edit_data=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Categoría")
        dialog.geometry("300x300")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Nombre:").pack(pady=5)
        ent_nombre = tk.Entry(dialog, width=30)
        ent_nombre.pack()
        if edit_data: ent_nombre.insert(0, edit_data.get('cNombre'))

        tk.Label(dialog, text="Descripción:").pack(pady=5)
        txt_desc = tk.Text(dialog, width=30, height=5)
        txt_desc.pack()
        if edit_data: txt_desc.insert("1.0", edit_data.get('cDescripcion', ''))

        def save():
            name = ent_nombre.get().strip()
            desc = txt_desc.get("1.0", tk.END).strip()
            if not name: return
            payload = {"cNombre": name, "cDescripcion": desc}

            if edit_data:
                res = APIClient.put(f"categorias/{edit_data['nCategoriaID']}", payload)
            else:
                res = APIClient.post("categorias", payload)

            if res.get('success'):
                dialog.destroy()
                self.refresh_categorias()
            else:
                messagebox.showerror("Error", res.get('message'))

        tk.Button(dialog, text="Guardar", command=save, bg="#a6e3a1", fg="black").pack(pady=15)

    def delete_categoria(self):
        sel = self.tree_categorias.selection()
        if not sel: return
        cat_id = self.tree_categorias.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Eliminar esta categoría?"):
            res = APIClient.delete(f"categorias/{cat_id}")
            if res.get('success'):
                self.refresh_categorias()
            else:
                messagebox.showerror("Error", res.get('message'))

    # ==========================================
    # 6. MODULE: GESTIÓN DE PRODUCTOS
    # ==========================================
    def _setup_productos(self):
        btn_frame = tk.Frame(self.tab_productos)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="➕ Agregar Producto", command=self.add_producto, bg="#a6e3a1", fg="black").pack(side="left", padx=5)
        tk.Button(btn_frame, text="✏️ Editar", command=self.edit_producto).pack(side="left", padx=5)
        tk.Button(btn_frame, text="❌ Eliminar", command=self.delete_producto, bg="#f38ba8", fg="black").pack(side="left", padx=5)

        self.tree_productos = ttk.Treeview(self.tab_productos, columns=("id", "nombre", "precio", "stock", "categoria", "tienda"), show="headings")
        self.tree_productos.heading("id", text="ID")
        self.tree_productos.heading("nombre", text="Nombre")
        self.tree_productos.heading("precio", text="Precio")
        self.tree_productos.heading("stock", text="Stock")
        self.tree_productos.heading("categoria", text="Categoría")
        self.tree_productos.heading("tienda", text="Tienda")
        
        self.tree_productos.column("id", width=50)
        self.tree_productos.column("nombre", width=180)
        self.tree_productos.column("precio", width=100)
        self.tree_productos.column("stock", width=80)
        self.tree_productos.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_productos(self):
        def work():
            return APIClient.get("productos") or []

        def on_done(data):
            self.tree_productos.delete(*self.tree_productos.get_children())
            for p in data:
                self.tree_productos.insert("", "end", values=(
                    p.get('nProductoID'), p.get('cNombre'), f"${float(p.get('nPrecio', 0)):,.2f}", p.get('nStock'), p.get('cCategoriaNombre'), p.get('cTiendaNombre')
                ))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando productos...")

    def add_producto(self):
        self.open_producto_dialog()

    def edit_producto(self):
        sel = self.tree_productos.selection()
        if not sel: return
        prod_id = self.tree_productos.item(sel[0])['values'][0]
        prod_data = APIClient.get(f"productos/{prod_id}")
        self.open_producto_dialog(prod_data.get('data') if prod_data.get('success') else None)

    def open_producto_dialog(self, edit_data=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Producto")
        dialog.geometry("400x500")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Nombre:").pack(pady=5)
        ent_nombre = tk.Entry(dialog, width=40)
        ent_nombre.pack()
        if edit_data: ent_nombre.insert(0, edit_data.get('cNombre'))

        tk.Label(dialog, text="Descripción:").pack(pady=5)
        txt_desc = tk.Text(dialog, width=40, height=4)
        txt_desc.pack()
        if edit_data: txt_desc.insert("1.0", edit_data.get('cDescripcion', ''))

        tk.Label(dialog, text="Precio ($):").pack(pady=5)
        ent_precio = tk.Entry(dialog, width=40)
        ent_precio.pack()
        if edit_data: ent_precio.insert(0, str(edit_data.get('nPrecio')))

        tk.Label(dialog, text="Stock:").pack(pady=5)
        ent_stock = tk.Entry(dialog, width=40)
        ent_stock.pack()
        if edit_data: ent_stock.insert(0, str(edit_data.get('nStock')))

        # Categoría
        tk.Label(dialog, text="Categoría:").pack(pady=5)
        cmb_cat = ttk.Combobox(dialog, state="readonly", width=37)
        cmb_cat.pack()
        cats_val = [f"{c['cNombre']} ({c['nCategoriaID']})" for c in self.categorias_list]
        cmb_cat['values'] = cats_val
        if edit_data and edit_data.get('nCategoriaFK'):
            for item in cats_val:
                if f"({edit_data['nCategoriaFK']})" in item:
                    cmb_cat.set(item)
                    break
        elif cats_val:
            cmb_cat.set(cats_val[0])

        # Tienda
        tk.Label(dialog, text="Tienda:").pack(pady=5)
        cmb_tienda = ttk.Combobox(dialog, state="readonly", width=37)
        cmb_tienda.pack()
        tiendas_val = [f"{t['cNombre']} ({t['nTiendaID']})" for t in self.tiendas_list]
        cmb_tienda['values'] = tiendas_val
        if edit_data and edit_data.get('nTiendaFK'):
            for item in tiendas_val:
                if f"({edit_data['nTiendaFK']})" in item:
                    cmb_tienda.set(item)
                    break
        elif tiendas_val:
            cmb_tienda.set(tiendas_val[0])

        def save():
            name = ent_nombre.get().strip()
            desc = txt_desc.get("1.0", tk.END).strip()
            price = ent_precio.get().strip()
            stock = ent_stock.get().strip()
            
            cat_str = cmb_cat.get()
            cat_id = int(cat_str.split("(")[-1].replace(")", "")) if cat_str else None
            
            tienda_str = cmb_tienda.get()
            tienda_id = int(tienda_str.split("(")[-1].replace(")", "")) if tienda_str else None

            payload = {
                "cNombre": name,
                "cDescripcion": desc,
                "nPrecio": float(price),
                "nStock": int(stock),
                "nCategoriaFK": cat_id,
                "nTiendaFK": tienda_id
            }

            if edit_data:
                res = APIClient.put(f"productos/{edit_data['nProductoID']}", payload)
            else:
                res = APIClient.post("productos", payload)

            if res.get('success'):
                dialog.destroy()
                self.refresh_productos()
            else:
                messagebox.showerror("Error", res.get('message'))

        tk.Button(dialog, text="Guardar", command=save, bg="#a6e3a1", fg="black").pack(pady=15)

    def delete_producto(self):
        sel = self.tree_productos.selection()
        if not sel: return
        p_id = self.tree_productos.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Eliminar este producto?"):
            res = APIClient.delete(f"productos/{p_id}")
            if res.get('success'):
                self.refresh_productos()
            else:
                messagebox.showerror("Error", res.get('message'))

    # ==========================================
    # 7. MODULE: GESTIÓN DE PEDIDOS
    # ==========================================
    def _setup_pedidos(self):
        btn_frame = tk.Frame(self.tab_pedidos)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="🔍 Ver Detalles", command=self.view_pedido).pack(side="left", padx=5)
        tk.Button(btn_frame, text="🔄 Cambiar Estado", command=self.change_pedido_estado, bg="#f9e2af", fg="black").pack(side="left", padx=5)

        self.tree_pedidos = ttk.Treeview(self.tab_pedidos, columns=("id", "cliente", "fecha", "total", "estado"), show="headings")
        self.tree_pedidos.heading("id", text="ID Pedido")
        self.tree_pedidos.heading("cliente", text="Cliente")
        self.tree_pedidos.heading("fecha", text="Fecha")
        self.tree_pedidos.heading("total", text="Total")
        self.tree_pedidos.heading("estado", text="Estado")
        self.tree_pedidos.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_pedidos(self):
        def work():
            return APIClient.get("pedidos") or []

        def on_done(data):
            self.tree_pedidos.delete(*self.tree_pedidos.get_children())
            for p in data:
                self.tree_pedidos.insert("", "end", values=(
                    p.get('nPedidoID'), f"{p.get('cNombre')} {p.get('cApellido')}", p.get('dFecha'), f"${float(p.get('nTotal', 0)):,.2f}", p.get('cEstadoNombre')
                ))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando pedidos...")

    def view_pedido(self):
        sel = self.tree_pedidos.selection()
        if not sel: return
        p_id = self.tree_pedidos.item(sel[0])['values'][0]
        res = APIClient.get(f"pedidos/{p_id}")
        if not res.get('success'): return
        p = res['data']

        dialog = tk.Toplevel(self.root)
        dialog.title(f"Detalle de Pedido #{p['nPedidoID']}")
        dialog.geometry("500x450")

        # Info general
        tk.Label(dialog, text=f"Pedido ID: {p['nPedidoID']}", font=("Helvetica", 12, "bold")).pack(anchor="w", padx=15, pady=5)
        tk.Label(dialog, text=f"Cliente: {p['cNombre']} {p['cApellido']} ({p['cEmail']})").pack(anchor="w", padx=15)
        tk.Label(dialog, text=f"Fecha: {p['dFecha']}").pack(anchor="w", padx=15)
        tk.Label(dialog, text=f"Dirección de Envío: {p.get('cViaPrincipal', '')} {p.get('cNumero', '')} - {p.get('cMunicipioNombre', '')}").pack(anchor="w", padx=15)
        tk.Label(dialog, text=f"Total: ${float(p['nTotal']):,.2f}", font=("Helvetica", 11, "bold"), fg="green").pack(anchor="w", padx=15, pady=5)

        # Productos listbox/table
        tk.Label(dialog, text="Productos:", font=("Helvetica", 10, "bold")).pack(anchor="w", padx=15, pady=(10, 5))
        tree = ttk.Treeview(dialog, columns=("prod", "cant", "precio", "subtotal"), show="headings", height=6)
        tree.heading("prod", text="Producto")
        tree.heading("cant", text="Cant")
        tree.heading("precio", text="Precio")
        tree.heading("subtotal", text="Subtotal")
        tree.column("cant", width=50)
        tree.column("precio", width=80)
        tree.column("subtotal", width=90)
        tree.pack(fill="both", expand=True, padx=15, pady=5)

        for d in p['detalles']:
            sub = float(d['nPrecioUnitario']) * int(d['nCantidad'])
            tree.insert("", "end", values=(d['cNombre'], d['nCantidad'], f"${float(d['nPrecioUnitario']):,.2f}", f"${sub:,.2f}"))

    def change_pedido_estado(self):
        sel = self.tree_pedidos.selection()
        if not sel: return
        p_id = self.tree_pedidos.item(sel[0])['values'][0]

        dialog = tk.Toplevel(self.root)
        dialog.title("Cambiar Estado de Pedido")
        dialog.geometry("300x150")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Seleccione el nuevo estado:").pack(pady=10)
        cmb_est = ttk.Combobox(dialog, state="readonly")
        cmb_est.pack(pady=5)
        
        est_val = [f"{e['cNombre']} ({e['nEstadoPedidoID']})" for e in self.estados_list]
        cmb_est['values'] = est_val
        if est_val: cmb_est.set(est_val[0])

        def save():
            est_str = cmb_est.get()
            est_id = int(est_str.split("(")[-1].replace(")", ""))
            res = APIClient.put(f"pedidos/{p_id}", {"nEstadoPedidoFK": est_id})
            if res.get('success'):
                dialog.destroy()
                self.refresh_pedidos()
            else:
                messagebox.showerror("Error", res.get('message'))

        tk.Button(dialog, text="Actualizar", command=save, bg="#a6e3a1", fg="black").pack(pady=10)

    # ==========================================
    # 8. MODULE: GESTIÓN DE ESTADOS DE PEDIDO
    # ==========================================
    def _setup_estados(self):
        btn_frame = tk.Frame(self.tab_estados)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="➕ Agregar Estado", command=self.add_estado, bg="#a6e3a1", fg="black").pack(side="left", padx=5)
        tk.Button(btn_frame, text="✏️ Editar", command=self.edit_estado).pack(side="left", padx=5)
        tk.Button(btn_frame, text="❌ Eliminar", command=self.delete_estado, bg="#f38ba8", fg="black").pack(side="left", padx=5)

        self.tree_estados = ttk.Treeview(self.tab_estados, columns=("id", "nombre"), show="headings")
        self.tree_estados.heading("id", text="ID")
        self.tree_estados.heading("nombre", text="Nombre del Estado")
        self.tree_estados.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_estados(self):
        def work():
            return APIClient.get("estados") or []

        def on_done(data):
            self.tree_estados.delete(*self.tree_estados.get_children())
            for e in data:
                self.tree_estados.insert("", "end", values=(e.get('nEstadoPedidoID'), e.get('cNombre')))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando estados...")

    def add_estado(self):
        name = simpledialog.askstring("Nuevo Estado", "Ingrese el nombre del estado:")
        if name:
            res = APIClient.post("estados", {"cNombre": name.strip()})
            if res.get('success'):
                self.refresh_estados()
            else:
                messagebox.showerror("Error", res.get('message'))

    def edit_estado(self):
        sel = self.tree_estados.selection()
        if not sel: return
        item = self.tree_estados.item(sel[0])['values']
        name = simpledialog.askstring("Editar Estado", "Modifique el nombre del estado:", initialvalue=item[1])
        if name:
            res = APIClient.put(f"estados/{item[0]}", {"cNombre": name.strip()})
            if res.get('success'):
                self.refresh_estados()
            else:
                messagebox.showerror("Error", res.get('message'))

    def delete_estado(self):
        sel = self.tree_estados.selection()
        if not sel: return
        est_id = self.tree_estados.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Eliminar este estado de pedido?"):
            res = APIClient.delete(f"estados/{est_id}")
            if res.get('success'):
                self.refresh_estados()
            else:
                messagebox.showerror("Error", res.get('message'))

    # ==========================================
    # 9. MODULE: GESTIÓN DE PQRS
    # ==========================================
    def _setup_pqrs(self):
        btn_frame = tk.Frame(self.tab_pqrs)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="💬 Ver Hilo y Responder", command=self.view_pqrs_hilo).pack(side="left", padx=5)
        tk.Button(btn_frame, text="🔒 Cerrar Ticket", command=self.close_pqrs_ticket, bg="#f38ba8", fg="black").pack(side="left", padx=5)

        self.tree_pqrs = ttk.Treeview(self.tab_pqrs, columns=("id", "cliente", "tienda", "asunto", "estado", "fecha"), show="headings")
        self.tree_pqrs.heading("id", text="ID PQRS")
        self.tree_pqrs.heading("cliente", text="Cliente")
        self.tree_pqrs.heading("tienda", text="Tienda")
        self.tree_pqrs.heading("asunto", text="Asunto")
        self.tree_pqrs.heading("estado", text="Estado")
        self.tree_pqrs.heading("fecha", text="Fecha de Creación")
        
        self.tree_pqrs.column("id", width=60)
        self.tree_pqrs.column("estado", width=100)
        self.tree_pqrs.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_pqrs(self):
        def work():
            return APIClient.get("pqrs") or []

        def on_done(data):
            self.tree_pqrs.delete(*self.tree_pqrs.get_children())
            for p in data:
                self.tree_pqrs.insert("", "end", values=(
                    p.get('nPQRSID'), f"{p.get('cClienteNombre')} {p.get('cClienteApellido')}", p.get('cTiendaNombre'), p.get('cAsunto'), p.get('cEstado'), p.get('dFechaCreacion')
                ))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando PQRS...")

    def view_pqrs_hilo(self):
        sel = self.tree_pqrs.selection()
        if not sel: return
        pqrs_id = self.tree_pqrs.item(sel[0])['values'][0]
        
        res = APIClient.get(f"pqrs/{pqrs_id}")
        if not res.get('success'): return
        pqrs = res['data']

        dialog = tk.Toplevel(self.root)
        dialog.title(f"Hilo de Discusión PQRS #{pqrs['nPQRSID']}")
        dialog.geometry("600x500")

        # Cabecera
        tk.Label(dialog, text=f"Asunto: {pqrs['cAsunto']}", font=("Helvetica", 12, "bold")).pack(anchor="w", padx=15, pady=5)
        tk.Label(dialog, text=f"Cliente: {pqrs['cClienteNombre']} | Tienda: {pqrs['cTiendaNombre']} | Estado: {pqrs['cEstado']}").pack(anchor="w", padx=15)

        # Chat Text Area
        chat_frame = tk.Frame(dialog)
        chat_frame.pack(fill="both", expand=True, padx=15, pady=10)
        
        txt_chat = tk.Text(chat_frame, state="disabled", wrap="word", bg="#f1f1f1")
        txt_chat.pack(fill="both", expand=True, side="left")
        
        scroll = ttk.Scrollbar(chat_frame, command=txt_chat.yview)
        scroll.pack(fill="y", side="right")
        txt_chat.configure(yscrollcommand=scroll.set)

        # Rellenar mensajes
        txt_chat.configure(state="normal")
        for msg in pqrs['hilo']:
            sender = f"{msg['cNombreRemitente']} ({msg['cRemitenteType']})"
            txt_chat.insert(tk.END, f"[{msg['dFecha']}] {sender}:\n{msg['cMensaje']}\n\n")
        txt_chat.configure(state="disabled")

        # Campo de Respuesta
        if pqrs['cEstado'] != 'Cerrado':
            reply_frame = tk.Frame(dialog)
            reply_frame.pack(fill="x", padx=15, pady=(0, 15))
            
            ent_msg = tk.Entry(reply_frame, font=("Helvetica", 10))
            ent_msg.pack(fill="x", side="left", expand=True, padx=(0, 10), ipady=5)
            
            def send_msg():
                txt = ent_msg.get().strip()
                if not txt: return
                
                # Suministrar el remitente según la sesión de escritorio (Admin)
                payload = {
                    "cRemitenteType": "Admin",
                    "nRemitenteID": SessionService.current_user['id'],
                    "cMensaje": txt
                }
                send_res = APIClient.post(f"pqrs/{pqrs_id}/reply", payload)
                if send_res.get('success'):
                    dialog.destroy()
                    self.view_pqrs_hilo()
                else:
                    messagebox.showerror("Error", send_res.get('message'))
            
            tk.Button(reply_frame, text="Responder", bg="#89b4fa", fg="black", command=send_msg).pack(side="right")

    def close_pqrs_ticket(self):
        sel = self.tree_pqrs.selection()
        if not sel: return
        pqrs_id = self.tree_pqrs.item(sel[0])['values'][0]
        if messagebox.askyesno("Confirmar", "¿Está seguro de cerrar esta PQRS? El cliente no podrá volver a responder."):
            res = APIClient.put(f"pqrs/{pqrs_id}/close", {})
            if res.get('success'):
                self.refresh_pqrs()
            else:
                messagebox.showerror("Error", res.get('message'))

    # ==========================================
    # 10. MODULE: GESTIÓN DE USUARIOS ADMINS
    # ==========================================
    def _setup_admins(self):
        btn_frame = tk.Frame(self.tab_admins)
        btn_frame.pack(fill="x", pady=10, padx=10)
        
        tk.Button(btn_frame, text="➕ Agregar Administrador", command=self.add_admin, bg="#a6e3a1", fg="black").pack(side="left", padx=5)
        tk.Button(btn_frame, text="❌ Eliminar", command=self.delete_admin, bg="#f38ba8", fg="black").pack(side="left", padx=5)

        self.tree_admins = ttk.Treeview(self.tab_admins, columns=("id", "nombre", "email"), show="headings")
        self.tree_admins.heading("id", text="ID Admin")
        self.tree_admins.heading("nombre", text="Nombre Completo")
        self.tree_admins.heading("email", text="Correo Electrónico")
        self.tree_admins.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def refresh_admins(self):
        def work():
            return APIClient.get("admins") or []

        def on_done(data):
            self.tree_admins.delete(*self.tree_admins.get_children())
            for a in data:
                self.tree_admins.insert("", "end", values=(a.get('nAdminID'), a.get('cNombre'), a.get('cEmail')))

        self.run_async(work, on_done, lambda e: messagebox.showerror("Error", str(e)), "Cargando administradores...")

    def add_admin(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Nuevo Administrador")
        dialog.geometry("300x250")
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(dialog, text="Nombre completo:").pack(pady=5)
        ent_nombre = tk.Entry(dialog, width=30)
        ent_nombre.pack()

        tk.Label(dialog, text="Correo electrónico:").pack(pady=5)
        ent_email = tk.Entry(dialog, width=30)
        ent_email.pack()

        tk.Label(dialog, text="Contraseña:").pack(pady=5)
        ent_pass = tk.Entry(dialog, show="*", width=30)
        ent_pass.pack()

        def save():
            name = ent_nombre.get().strip()
            email = ent_email.get().strip()
            pwd = ent_pass.get().strip()
            if not name or not email or not pwd: return

            payload = {"cNombre": name, "cEmail": email, "cPassword": pwd}
            res = APIClient.post("admins", payload)
            if res.get('success'):
                dialog.destroy()
                self.refresh_admins()
            else:
                messagebox.showerror("Error", res.get('message'))

        tk.Button(dialog, text="Crear", command=save, bg="#a6e3a1", fg="black").pack(pady=15)

    def delete_admin(self):
        sel = self.tree_admins.selection()
        if not sel: return
        admin_id = self.tree_admins.item(sel[0])['values'][0]
        if admin_id == SessionService.current_user['id']:
            messagebox.showerror("Error", "No puedes eliminar tu propio usuario administrador.")
            return
        if messagebox.askyesno("Confirmar", "¿Eliminar este administrador de la plataforma?"):
            res = APIClient.delete(f"admins/{admin_id}")
            if res.get('success'):
                self.refresh_admins()
            else:
                messagebox.showerror("Error", res.get('message'))
