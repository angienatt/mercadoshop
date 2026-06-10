class PQRSModel {
    static API_URL = "http://localhost:5000";

    static async getByCliente(clienteId) {
        const res = await fetch(`${this.API_URL}/pqrs/cliente/${clienteId}`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async getByTienda(tiendaId) {
        const res = await fetch(`${this.API_URL}/pqrs/tienda/${tiendaId}`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async getDetails(pqrsId) {
        const res = await fetch(`${this.API_URL}/pqrs/${pqrsId}`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async create(clienteId, tiendaId, asunto, mensajeInicial) {
        const res = await fetch(`${this.API_URL}/pqrs`, {
            method: "POST",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify({ nClienteFK: clienteId, nTiendaFK: tiendaId, cAsunto: asunto, cMensajeInicial: mensajeInicial })
        });
        return await res.json();
    }

    static async addReply(pqrsId, remitenteType, remitenteId, mensaje) {
        const res = await fetch(`${this.API_URL}/pqrs/${pqrsId}/reply`, {
            method: "POST",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify({ cRemitenteType: remitenteType, nRemitenteID: remitenteId, cMensaje: mensaje })
        });
        return await res.json();
    }

    static async close(pqrsId) {
        const res = await fetch(`${this.API_URL}/pqrs/${pqrsId}/close`, {
            method: "PUT",
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }
}
