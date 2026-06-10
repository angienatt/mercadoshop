class App {
    constructor() {
        this.currentUser = null;
        this.currentRoleType = null; // 'cliente' o 'trabajador'

        this.clientController = new ClientController(this);
        this.storeController = new StoreController(this);
    }

    init() {
        // Enlazar navegación de la barra superior
        document.querySelectorAll("[data-target]").forEach(link => {
            link.addEventListener("click", (e) => {
                e.preventDefault();
                const target = e.target.closest("[data-target]").getAttribute("data-target");
                this.showView(target);
            });
        });

        // Enlazar formularios de Auth
        const loginForm = document.getElementById("form-login");
        if (loginForm) {
            loginForm.addEventListener("submit", (e) => this.handleLogin(e));
        }

        const regForm = document.getElementById("form-register");
        if (regForm) {
            regForm.addEventListener("submit", (e) => this.handleRegister(e));
        }

        // Cargar sesión guardada si existe
        const session = AuthModel.getSession();
        if (session) {
            this.currentUser = session.user;
            // Deducir tipo de cuenta de rol
            this.currentRoleType = (session.user.rol === 'cliente') ? 'cliente' : 'trabajador';
            this.updateNavbar();
            
            if (this.currentRoleType === 'cliente') {
                this.showView("client-catalog");
            } else {
                this.showView("store-dashboard");
            }
        } else {
            this.showView("client-catalog"); // Público por defecto
            this.updateNavbar();
        }
    }

    async handleLogin(e) {
        e.preventDefault();
        const email = document.getElementById("login-email").value.trim();
        const pass = document.getElementById("login-password").value;
        const role = document.getElementById("login-role").value;

        const res = await AuthModel.login(email, pass, role);
        if (res.success) {
            this.currentUser = res.user;
            this.currentRoleType = role;
            this.updateNavbar();
            
            if (role === 'cliente') {
                this.showView("client-catalog");
            } else {
                this.showView("store-dashboard");
            }
            document.getElementById("form-login").reset();
        } else {
            alert(res.message || "Error al iniciar sesión.");
        }
    }

    async handleRegister(e) {
        e.preventDefault();
        const name = document.getElementById("reg-name").value.trim();
        const ape = document.getElementById("reg-lastname").value.trim();
        const email = document.getElementById("reg-email").value.trim();
        const pass = document.getElementById("reg-password").value;
        const tel = document.getElementById("reg-phone").value.trim();

        const res = await AuthModel.register(name, ape, email, pass, tel);
        if (res.success) {
            alert("Registro exitoso. Ya puede iniciar sesión.");
            this.showView("login");
            document.getElementById("form-register").reset();
        } else {
            alert(res.message || "Error al registrarse.");
        }
    }

    handleLogout() {
        AuthModel.logout();
        this.currentUser = null;
        this.currentRoleType = null;
        this.storeController.storeInfo = null; // Limpiar cache de tienda
        this.updateNavbar();
        this.showView("login");
    }

    updateNavbar() {
        const guestLinks = document.getElementById("links-guest");
        const clientLinks = document.getElementById("links-client");
        const storeLinks = document.getElementById("links-store");

        guestLinks.style.display = "none";
        clientLinks.style.display = "none";
        storeLinks.style.display = "none";

        if (!this.currentUser) {
            guestLinks.style.display = "flex";
        } else if (this.currentRoleType === 'cliente') {
            clientLinks.style.display = "flex";
            document.getElementById("client-user-name").textContent = `👤 ${this.currentUser.nombre}`;
        } else {
            storeLinks.style.display = "flex";
            document.getElementById("store-user-name").textContent = `💼 ${this.currentUser.nombre} (${this.currentUser.rol})`;
        }
    }

    showView(viewId) {
        // Ocultar todas las vistas
        document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
        
        // Quitar la clase active de la navegación
        document.querySelectorAll("[data-target]").forEach(l => l.classList.remove("active"));
        const navLink = document.querySelector(`[data-target="${viewId}"]`);
        if (navLink) navLink.classList.add("active");

        // Mostrar vista deseada
        const targetView = document.getElementById(`view-${viewId}`);
        if (targetView) {
            targetView.classList.add("active");
            
            // Cargar datos asíncronos específicos de la vista
            if (viewId === "client-catalog") {
                this.clientController.loadCatalog();
            } else if (viewId === "client-cart") {
                this.clientController.loadCart();
            } else if (viewId === "client-orders") {
                this.clientController.loadOrders();
            } else if (viewId === "client-addresses") {
                this.clientController.loadAddresses();
            } else if (viewId === "client-pqrs") {
                this.clientController.loadPQRS();
            } else if (viewId === "store-dashboard") {
                this.storeController.loadDashboard();
            } else if (viewId === "store-products") {
                this.storeController.loadInventory();
            } else if (viewId === "store-orders") {
                this.storeController.loadOrders();
            } else if (viewId === "store-pqrs") {
                this.storeController.loadPQRS();
            }
        }
    }
}

// Iniciar aplicación
let appController;
document.addEventListener("DOMContentLoaded", () => {
    appController = new App();
    appController.init();
});
