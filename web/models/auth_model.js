class AuthModel {
    static API_URL = "http://localhost:5000";

    static async login(email, password, roleType) {
        try {
            const response = await fetch(`${this.API_URL}/login`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ email, password, role_type: roleType })
            });
            const data = await response.json();
            if (data.success) {
                this.setSession(data.token, data.user);
            }
            return data;
        } catch (error) {
            return { success: false, message: `Error de conexión: ${error.message}` };
        }
    }

    static async register(nombre, apellido, email, password, telefono) {
        try {
            const response = await fetch(`${this.API_URL}/clientes`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ cNombre: nombre, cApellido: apellido, cEmail: email, cPassword: password, cTelefono: telefono })
            });
            return await response.json();
        } catch (error) {
            return { success: false, message: `Error de conexión: ${error.message}` };
        }
    }

    static setSession(token, user) {
        localStorage.setItem("ms_token", token);
        localStorage.setItem("ms_user", JSON.stringify(user));
    }

    static getSession() {
        const token = localStorage.getItem("ms_token");
        const user = localStorage.getItem("ms_user");
        if (token && user) {
            return { token, user: JSON.parse(user) };
        }
        return null;
    }

    static logout() {
        localStorage.removeItem("ms_token");
        localStorage.removeItem("ms_user");
    }

    static getHeaders() {
        const token = localStorage.getItem("ms_token");
        const headers = { "Content-Type": "application/json" };
        if (token) {
            headers["Authorization"] = `Bearer ${token}`;
        }
        return headers;
    }
}
