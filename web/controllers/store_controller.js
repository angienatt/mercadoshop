class StoreController {
    constructor(app) {
        this.app = app;
        this.storeInfo = null;
    }

    async getStoreAssigned() {
        if (this.storeInfo) return this.storeInfo;
        const user = this.app.currentUser;
        if (!user) return null;

        try {
            // Obtener el trabajador y su tienda asociada desde la API
            const res = await fetch(`${AuthModel.API_URL}/trabajadores`, {
                headers: AuthModel.getHeaders()
            });
            const workers = await res.json();
            const currentWorker = workers.find(w => w.nTrabajadorID === user.id);
            
            if (currentWorker && currentWorker.tienda) {
                this.storeInfo = {
                    nTiendaID: currentWorker.tienda.nTiendaFK,
                    cNombre: currentWorker.tienda.cTiendaNombre
                };
                return this.storeInfo;
            }
        } catch (error) {
            console.error("Error al obtener la tienda del trabajador:", error);
        }
        return null;
    }

    async loadDashboard() {
        const container = document.getElementById("view-store-dashboard");
        container.classList.add("active");
        
        const store = await this.getStoreAssigned();
        if (!store) {
            container.innerHTML = `<p style="color:var(--danger); padding:20px;">No tienes ninguna tienda asignada. Contacta al administrador.</p>`;
            return;
        }

        try {
            const storeDetailsRes = await fetch(`${AuthModel.API_URL}/tiendas/${store.nTiendaID}`);
            const storeDetails = await storeDetailsRes.json();
            
            const products = await ProductModel.getByTienda(store.nTiendaID);
            const orders = await OrderModel.getByTienda(store.nTiendaID);

            StoreView.renderDashboard(
                container, 
                storeDetails, 
                products, 
                orders, 
                this.handleSaveStoreInfo.bind(this)
            );
        } catch (error) {
            container.innerHTML = `<p>Error cargando dashboard de la tienda.</p>`;
        }
    }

    async handleSaveStoreInfo(nombre, descripcion) {
        const store = await this.getStoreAssigned();
        try {
            // Traer detalles completos para conservar dirección
            const resDetails = await fetch(`${AuthModel.API_URL}/tiendas/${store.nTiendaID}`);
            const t = await resDetails.json();

            const payload = {
                cNombre: nombre,
                cDescripcion: descripcion,
                cViaPrincipal: t.cViaPrincipal || "Calle Principal",
                cNumero: t.cNumero || "123",
                cDetalle: t.cDetalle || "",
                nMunicipioFK: t.nMunicipioFK || 1
            };

            const res = await fetch(`${AuthModel.API_URL}/tiendas/${store.nTiendaID}`, {
                method: "PUT",
                headers: AuthModel.getHeaders(),
                body: JSON.stringify(payload)
            });
            const data = await res.json();
            if (data.success) {
                alert("Información de la tienda actualizada.");
                this.loadDashboard();
            } else {
                alert(data.message);
            }
        } catch (error) {
            alert("Error al actualizar la tienda.");
        }
    }

    async loadInventory() {
        const container = document.getElementById("view-store-products");
        const store = await this.getStoreAssigned();
        if (!store) return;

        try {
            const products = await ProductModel.getByTienda(store.nTiendaID);
            const categories = await ProductModel.getCategories();
            StoreView.renderProducts(
                container, 
                products, 
                categories, 
                this.handleSaveProduct.bind(this), 
                this.handleDeleteProduct.bind(this)
            );
        } catch (error) {
            container.innerHTML = `<p>Error cargando inventario.</p>`;
        }
    }

    async handleSaveProduct(id, payload) {
        const store = await this.getStoreAssigned();
        payload.nTiendaFK = store.nTiendaID;

        try {
            let res;
            if (id) {
                res = await ProductModel.update(id, payload);
            } else {
                res = await ProductModel.create(payload);
            }
            if (res.success) {
                this.loadInventory();
            } else {
                alert(res.message);
            }
        } catch (error) {
            alert("Error al guardar producto.");
        }
    }

    async handleDeleteProduct(id) {
        if (!confirm("¿Está seguro de eliminar este producto?")) return;
        try {
            const res = await ProductModel.delete(id);
            if (res.success) {
                this.loadInventory();
            } else {
                alert(res.message);
            }
        } catch (error) {
            alert("Error al eliminar producto.");
        }
    }

    async loadOrders() {
        const container = document.getElementById("view-store-orders");
        const store = await this.getStoreAssigned();
        if (!store) return;

        try {
            const orders = await OrderModel.getByTienda(store.nTiendaID);
            const statuses = await OrderModel.getEstados();
            StoreView.renderOrders(
                container, 
                orders, 
                statuses, 
                this.handleUpdateOrderStatus.bind(this), 
                this.handleViewOrderDetails.bind(this)
            );
        } catch (error) {
            container.innerHTML = `<p>Error cargando pedidos.</p>`;
        }
    }

    async handleUpdateOrderStatus(pedidoId, estadoId) {
        const res = await OrderModel.updateStatus(pedidoId, estadoId);
        if (res.success) {
            alert("Estado del pedido actualizado.");
            this.loadOrders();
        } else {
            alert(res.message);
        }
    }

    async handleViewOrderDetails(pedidoId) {
        const res = await OrderModel.getDetails(pedidoId);
        if (res.success) {
            const modal = document.createElement("div");
            modal.style.position = "fixed";
            modal.style.top = "0";
            modal.style.left = "0";
            modal.style.width = "100vw";
            modal.style.height = "100vh";
            modal.style.background = "rgba(0,0,0,0.6)";
            modal.style.zIndex = "1000";
            modal.style.display = "flex";
            modal.style.justifyContent = "center";
            modal.style.alignItems = "center";
            
            document.body.appendChild(modal);
            ClientView.renderOrderDetails(modal, res.data);
        }
    }

    async loadPQRS() {
        const container = document.getElementById("view-store-pqrs");
        const store = await this.getStoreAssigned();
        if (!store) return;

        try {
            const tickets = await PQRSModel.getByTienda(store.nTiendaID);
            let rowsHtml = "";
            tickets.forEach(t => {
                rowsHtml += `
                    <tr>
                        <td>#${t.nPQRSID}</td>
                        <td>${t.cClienteNombre} ${t.cClienteApellido}</td>
                        <td>${t.cAsunto}</td>
                        <td><span style="font-weight:600; color:${t.cEstado === 'Cerrado' ? 'var(--danger)' : 'var(--success)'}">${t.cEstado}</span></td>
                        <td>
                            <button class="btn btn-secondary btn-chat" data-id="${t.nPQRSID}" style="padding:6px 12px; font-size:0.85rem;">💬 Chatear</button>
                            ${t.cEstado !== 'Cerrado' ? `<button class="btn btn-danger btn-close" data-id="${t.nPQRSID}" style="padding:6px 12px; font-size:0.85rem;">🔒 Cerrar</button>` : ''}
                        </td>
                    </tr>
                `;
            });

            container.innerHTML = `
                <h2>PQRS Recibidas de Clientes</h2>
                <div class="glass-card" style="margin-top:20px;">
                    <table>
                        <thead>
                            <tr>
                                <th>ID PQRS</th>
                                <th>Cliente</th>
                                <th>Asunto</th>
                                <th>Estado</th>
                                <th>Acciones</th>
                            </tr>
                        </thead>
                        <tbody>${rowsHtml || '<tr><td colspan="5" style="text-align:center;">No se han recibido tickets PQRS.</td></tr>'}</tbody>
                    </table>
                </div>
            `;

            container.querySelectorAll(".btn-chat").forEach(btn => {
                btn.addEventListener("click", (e) => {
                    const id = e.target.getAttribute("data-id");
                    this.handleOpenPQRSThread(id);
                });
            });

            container.querySelectorAll(".btn-close").forEach(btn => {
                btn.addEventListener("click", async (e) => {
                    const id = e.target.getAttribute("data-id");
                    if (confirm("¿Está seguro de cerrar esta PQRS?")) {
                        const res = await PQRSModel.close(id);
                        if (res.success) this.loadPQRS();
                    }
                });
            });

        } catch (error) {
            container.innerHTML = `<p>Error cargando PQRS.</p>`;
        }
    }

    async handleOpenPQRSThread(pqrsId) {
        const res = await PQRSModel.getDetails(pqrsId);
        if (!res.success) return;
        const pqrs = res.data;

        const modal = document.createElement("div");
        modal.style.position = "fixed";
        modal.style.top = "0";
        modal.style.left = "0";
        modal.style.width = "100vw";
        modal.style.height = "100vh";
        modal.style.background = "rgba(0,0,0,0.6)";
        modal.style.zIndex = "1000";
        modal.style.display = "flex";
        modal.style.justifyContent = "center";
        modal.style.alignItems = "center";
        document.body.appendChild(modal);

        modal.innerHTML = `
            <div class="glass-card" style="width:90%; max-width:600px; position:relative;">
                <button class="btn btn-secondary" onclick="this.parentElement.parentElement.remove()" style="position:absolute; right:15px; top:15px; padding:6px 10px;">✕</button>
                <h3 style="margin-bottom:5px;">Conversación PQRS #${pqrs.nPQRSID}</h3>
                <p style="font-size:0.9rem; color:var(--text-secondary); margin-bottom:15px;">Asunto: <strong>${pqrs.cAsunto}</strong> | Cliente: ${pqrs.cClienteNombre}</p>
                
                <div class="chat-box" id="modal-chat-box"></div>
                
                ${pqrs.cEstado !== 'Cerrado' ? `
                    <div style="display:flex; gap:10px;">
                        <input type="text" id="reply-msg" placeholder="Responder al cliente..." style="flex-grow:1;">
                        <button class="btn btn-primary" id="btn-send-reply">Enviar</button>
                    </div>
                ` : `<p style="text-align:center; color:var(--danger); font-weight:600;">Este ticket está CERRADO.</p>`}
            </div>
        `;

        const chatBox = modal.querySelector("#modal-chat-box");
        pqrs.hilo.forEach(h => {
            const isSelf = h.cRemitenteType === 'Trabajador';
            chatBox.innerHTML += `
                <div class="chat-message ${isSelf ? 'self' : 'other'}">
                    <div>${h.cMensaje}</div>
                    <div class="meta">${h.cNombreRemitente} | ${new Date(h.dFecha).toLocaleTimeString()}</div>
                </div>
            `;
        });
        chatBox.scrollTop = chatBox.scrollHeight;

        if (pqrs.cEstado !== 'Cerrado') {
            modal.querySelector("#btn-send-reply").addEventListener("click", async () => {
                const txt = modal.querySelector("#reply-msg").value.trim();
                if (!txt) return;
                
                const rep = await PQRSModel.addReply(pqrs.nPQRSID, 'Trabajador', this.app.currentUser.id, txt);
                if (rep.success) {
                    modal.remove();
                    this.handleOpenPQRSThread(pqrs.nPQRSID);
                } else {
                    alert(rep.message);
                }
            });
        }
    }
}
