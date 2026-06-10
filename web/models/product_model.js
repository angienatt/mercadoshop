class ProductModel {
    static API_URL = "http://localhost:5000";

    // --- Productos ---
    static async getAll() {
        const res = await fetch(`${this.API_URL}/productos`);
        return await res.json();
    }

    static async getById(id) {
        const res = await fetch(`${this.API_URL}/productos/${id}`);
        return await res.json();
    }

    static async getByTienda(tiendaId) {
        const res = await fetch(`${this.API_URL}/productos/tienda/${tiendaId}`);
        return await res.json();
    }

    static async create(productData) {
        const res = await fetch(`${this.API_URL}/productos`, {
            method: "POST",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify(productData)
        });
        return await res.json();
    }

    static async update(id, productData) {
        const res = await fetch(`${this.API_URL}/productos/${id}`, {
            method: "PUT",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify(productData)
        });
        return await res.json();
    }

    static async delete(id) {
        const res = await fetch(`${this.API_URL}/productos/${id}`, {
            method: "DELETE",
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    // --- Categorías ---
    static async getCategories() {
        const res = await fetch(`${this.API_URL}/categorias`);
        return await res.json();
    }

    // --- Carrito ---
    static async getCart(clienteId) {
        const res = await fetch(`${this.API_URL}/carrito/${clienteId}`, {
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }

    static async addToCart(clienteId, productoId, cantidad) {
        const res = await fetch(`${this.API_URL}/carrito`, {
            method: "POST",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify({ nClienteFK: clienteId, nProductoFK: productoId, nCantidad: cantidad })
        });
        return await res.json();
    }

    static async updateCartQuantity(carritoId, cantidad) {
        const res = await fetch(`${this.API_URL}/carrito/${carritoId}`, {
            method: "PUT",
            headers: AuthModel.getHeaders(),
            body: JSON.stringify({ nCantidad: cantidad })
        });
        return await res.json();
    }

    static async removeFromCart(carritoId) {
        const res = await fetch(`${this.API_URL}/carrito/${carritoId}`, {
            method: "DELETE",
            headers: AuthModel.getHeaders()
        });
        return await res.json();
    }
}
