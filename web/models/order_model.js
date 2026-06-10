class OrderModel {
    static API_URL = "http://localhost:5000";

    // --- Pedidos ---
    static async getByCliente(clienteId) {
        const res = await fetch(`${this.API_URL}/pedidos/cliente/${clienteId}`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async getByTienda(tiendaId) {
        const res = await fetch(`${this.API_URL}/pedidos/tienda/${tiendaId}`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async getDetails(pedidoId) {
        const res = await fetch(`${this.API_URL}/pedidos/${pedidoId}`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async create(clienteId, direccionId, metodoPago) {
        const res = await fetch(`${this.API_URL}/pedidos`, {
            method: "POST",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify({ nClienteFK: clienteId, nDireccionFK: direccionId, cMetodoPago: metodoPago })
        });
        return await res.json();
    }

    static async updateStatus(pedidoId, estadoId) {
        const res = await fetch(`${this.API_URL}/pedidos/${pedidoId}`, {
            method: "PUT",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify({ nEstadoPedidoFK: estadoId })
        });
        return await res.json();
    }

    // --- Direcciones ---
    static async getAddresses(clienteId) {
        const res = await fetch(`${this.API_URL}/clientes/${clienteId}/direcciones`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async addAddress(clienteId, viaPrincipal, numero, detalle, municipioFk) {
        const res = await fetch(`${this.API_URL}/clientes/${clienteId}/direcciones`, {
            method: "POST",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify({ cViaPrincipal: viaPrincipal, cNumero: numero, cDetalle: detalle, nMunicipioFK: municipioFk })
        });
        return await res.json();
    }

    static async removeAddress(clienteId, direccionId) {
        const res = await fetch(`${this.API_URL}/clientes/${clienteId}/direcciones/${direccionId}`, {
            method: "DELETE",
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    // --- Auxiliares Geográficos ---
    static async getDepartamentos() {
        const res = await fetch(`${this.API_URL}/departamentos`);
        return await res.json();
    }

    static async getMunicipiosByDepartamento(depId) {
        const res = await fetch(`${this.API_URL}/municipios/departamento/${depId}`);
        return await res.json();
    }

    static async getEstados() {
        const res = await fetch(`${this.API_URL}/estados`);
        return await res.json();
    }
}
