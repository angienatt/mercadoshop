class ClientController {
    constructor(app) {
        self = this;
        this.app = app;
    }

    async loadCatalog() {
        const container = document.getElementById("view-client-catalog");
        container.classList.add("active");
        
        try {
            const products = await ProductModel.getAll();
            const categories = await ProductModel.getCategories();
            ClientView.renderCatalog(
                container, 
                products, 
                categories, 
                this.handleAddToCart.bind(this), 
                this.handleInitPQRS.bind(this)
            );
        } catch (error) {
            container.innerHTML = `<p style="color:var(--danger);">Error cargando catálogo: ${error.message}</p>`;
        }
    }

    async handleAddToCart(productoId) {
        const user = this.app.currentUser;
        if (!user) {
            alert("Debe iniciar sesión para agregar al carrito.");
            this.app.showView("login");
            return;
        }

        try {
            const res = await ProductModel.addToCart(user.id, productoId, 1);
            alert("Producto agregado al carrito con éxito.");
        } catch (error) {
            alert(`Error al agregar al carrito: ${error.message}`);
        }
    }

    handleInitPQRS(tiendaId, tiendaNombre) {
        const user = this.app.currentUser;
        if (!user) {
            alert("Inicie sesión para crear una PQRS.");
            return;
        }

        const asunto = prompt(`Ingrese el asunto de la PQRS para ${tiendaNombre}:`);
        if (!asunto) return;
        
        const mensaje = prompt(`Ingrese su mensaje inicial para la tienda:`);
        if (!mensaje) return;

        PQRSModel.create(user.id, tiendaId, asunto, mensaje)
            .then(res => {
                if (res.success) {
                    alert("PQRS creada exitosamente.");
                    this.loadPQRS();
                } else {
                    alert(res.message);
                }
            });
    }

    async loadCart() {
        const container = document.getElementById("view-client-cart");
        const user = this.app.currentUser;
        if (!user) return;

        try {
            const items = await ProductModel.getCart(user.id);
            const addresses = await OrderModel.getAddresses(user.id);
            ClientView.renderCart(
                container, 
                items, 
                addresses, 
                this.handleUpdateCartQty.bind(this), 
                this.handleRemoveCartItem.bind(this), 
                this.handleCheckout.bind(this)
            );
        } catch (error) {
            container.innerHTML = `<p>Error cargando carrito.</p>`;
        }
    }

    async handleUpdateCartQty(carritoId, qty) {
        await ProductModel.updateCartQuantity(carritoId, qty);
        this.loadCart();
    }

    async handleRemoveCartItem(carritoId) {
        await ProductModel.removeFromCart(carritoId);
        this.loadCart();
    }

    async handleCheckout(direccionId, metodoPago) {
        const user = this.app.currentUser;
        const res = await OrderModel.create(user.id, direccionId, metodoPago);
        if (res.success) {
            alert(res.message);
            this.app.showView("client-orders");
        } else {
            alert(res.message);
        }
    }

    async loadOrders() {
        const container = document.getElementById("view-client-orders");
        const user = this.app.currentUser;
        if (!user) return;

        try {
            const orders = await OrderModel.getByCliente(user.id);
            ClientView.renderOrders(container, orders, this.handleViewOrderDetails.bind(this));
        } catch (error) {
            container.innerHTML = `<p>Error cargando pedidos.</p>`;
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

    async loadAddresses() {
        const container = document.getElementById("view-client-addresses");
        const user = this.app.currentUser;
        if (!user) return;

        try {
            const addresses = await OrderModel.getAddresses(user.id);
            const depts = await OrderModel.getDepartamentos();
            ClientView.renderAddresses(
                container, 
                addresses, 
                depts, 
                this.handleAddAddress.bind(this), 
                this.handleRemoveAddress.bind(this)
            );
        } catch (error) {
            container.innerHTML = `<p>Error cargando direcciones.</p>`;
        }
    }

    async handleAddAddress(via, num, det, munId) {
        const user = this.app.currentUser;
        const res = await ClienteController.addAddress ? 
            await OrderModel.addAddress(user.id, via, num, det, munId) : 
            await OrderModel.addAddress(user.id, via, num, det, munId);
        if (res.success) {
            this.loadAddresses();
        } else {
            alert(res.message);
        }
    }

    async handleRemoveAddress(direccionId) {
        const user = this.app.currentUser;
        const res = await OrderModel.removeAddress(user.id, direccionId);
        if (res.success) {
            this.loadAddresses();
        } else {
            alert(res.message);
        }
    }

    async loadPQRS() {
        const container = document.getElementById("view-client-pqrs");
        const user = this.app.currentUser;
        if (!user) return;

        try {
            const tickets = await PQRSModel.getByCliente(user.id);
            let rowsHtml = "";
            tickets.forEach(t => {
                rowsHtml += `
                    <tr>
                        <td>#${t.nPQRSID}</td>
                        <td>${t.cTiendaNombre}</td>
                        <td>${t.cAsunto}</td>
                        <td><span style="font-weight:600; color:${t.cEstado === 'Cerrado' ? 'var(--danger)' : 'var(--success)'}">${t.cEstado}</span></td>
                        <td>
                            <button class="btn btn-secondary btn-chat" data-id="${t.nPQRSID}" style="padding:6px 12px; font-size:0.85rem;">💬 Chat</button>
                        </td>
                    </tr>
                `;
            });

            container.innerHTML = `
                <h2>Mis Tickets de PQRS</h2>
                <div class="glass-card" style="margin-top:20px;">
                    <table>
                        <thead>
                            <tr>
                                <th>ID PQRS</th>
                                <th>Tienda</th>
                                <th>Asunto</th>
                                <th>Estado</th>
                                <th>Acciones</th>
                            </tr>
                        </thead>
                        <tbody>${rowsHtml || '<tr><td colspan="5" style="text-align:center;">No tienes PQRS creadas.</td></tr>'}</tbody>
                    </table>
                </div>
            `;

            container.querySelectorAll(".btn-chat").forEach(btn => {
                btn.addEventListener("click", (e) => {
                    const id = e.target.getAttribute("data-id");
                    this.handleOpenPQRSThread(id);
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
                <p style="font-size:0.9rem; color:var(--text-secondary); margin-bottom:15px;">Asunto: <strong>${pqrs.cAsunto}</strong> | Tienda: ${pqrs.cTiendaNombre}</p>
                
                <div class="chat-box" id="modal-chat-box"></div>
                
                ${pqrs.cEstado !== 'Cerrado' ? `
                    <div style="display:flex; gap:10px;">
                        <input type="text" id="reply-msg" placeholder="Escribe tu mensaje..." style="flex-grow:1;">
                        <button class="btn btn-primary" id="btn-send-reply">Enviar</button>
                    </div>
                ` : `<p style="text-align:center; color:var(--danger); font-weight:600;">Este ticket está CERRADO.</p>`}
            </div>
        `;

        const chatBox = modal.querySelector("#modal-chat-box");
        pqrs.hilo.forEach(h => {
            const isSelf = h.cRemitenteType === 'Cliente';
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
                const txt = modal.querySelector("#reply-msg").value.strip ? modal.querySelector("#reply-msg").value.strip() : modal.querySelector("#reply-msg").value.trim();
                if (!txt) return;
                
                const rep = await PQRSModel.addReply(pqrs.nPQRSID, 'Cliente', this.app.currentUser.id, txt);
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
