class ClientView {
    static renderCatalog(container, products, categories, onAddToCart, onAddPQRS) {
        if (!products || products.length === 0) {
            container.innerHTML = `<div class="glass-card" style="text-align:center; padding: 40px;"><p>No hay productos disponibles en el catálogo.</p></div>`;
            return;
        }

        let catFilterHtml = `<option value="all">Todas las categorías</option>`;
        categories.forEach(c => {
            catFilterHtml += `<option value="${c.nCategoriaID}">${c.cNombre}</option>`;
        });

        container.innerHTML = `
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 20px; flex-wrap: wrap; gap: 15px;">
                <h2>Catálogo de Productos</h2>
                <div style="display:flex; gap: 15px; width: 300px;">
                    <select id="filter-category">${catFilterHtml}</select>
                </div>
            </div>
            <div class="grid-catalog" id="catalog-list"></div>
        `;

        const catalogList = container.querySelector("#catalog-list");
        this.renderCatalogItems(catalogList, products, onAddToCart, onAddPQRS);

        // Enlazar filtro
        const filterSelect = container.querySelector("#filter-category");
        filterSelect.addEventListener("change", (e) => {
            const val = e.target.value;
            const filtered = val === "all" ? products : products.filter(p => p.nCategoriaFK == val);
            this.renderCatalogItems(catalogList, filtered, onAddToCart, onAddPQRS);
        });
    }

    static renderCatalogItems(container, products, onAddToCart, onAddPQRS) {
        if (products.length === 0) {
            container.innerHTML = `<div style="grid-column: 1/-1; text-align:center; padding:40px;"><p>No hay productos en esta categoría.</p></div>`;
            return;
        }
        
        container.innerHTML = "";
        products.forEach(p => {
            const card = document.createElement("div");
            card.className = "glass-card product-card";
            card.innerHTML = `
                <span class="store-tag">🏪 ${p.cTiendaNombre}</span>
                <h3 style="margin: 8px 0; font-size:1.2rem;">${p.cNombre}</h3>
                <p style="font-size:0.85rem; color:var(--text-secondary); flex-grow:1;">${p.cDescripcion || 'Sin descripción.'}</p>
                <div class="price">$${parseFloat(p.nPrecio).toLocaleString('es-CO', { minimumFractionDigits: 2 })}</div>
                <div style="font-size:0.8rem; color:var(--text-secondary); margin-bottom: 12px;">Stock disponible: <strong>${p.nStock}</strong></div>
                <div style="display:flex; gap: 8px;">
                    <button class="btn btn-primary btn-add-cart" style="flex-grow:1;" ${p.nStock <= 0 ? 'disabled' : ''}>
                        ${p.nStock > 0 ? '🛒 Añadir' : 'Agotado'}
                    </button>
                    <button class="btn btn-secondary btn-pqrs-ticket" title="Enviar PQRS a esta tienda">💬 PQRS</button>
                </div>
            `;

            // Clicks
            card.querySelector(".btn-add-cart").addEventListener("click", () => onAddToCart(p.nProductoID));
            card.querySelector(".btn-pqrs-ticket").addEventListener("click", () => onAddPQRS(p.nTiendaFK, p.cTiendaNombre));

            container.appendChild(card);
        });
    }

    static renderCart(container, items, addresses, onUpdateQty, onRemoveItem, onCheckout) {
        if (!items || items.length === 0) {
            container.innerHTML = `
                <h2>Tu Carrito de Compras</h2>
                <div class="glass-card" style="text-align:center; padding: 40px; margin-top:20px;">
                    <p style="margin-bottom:20px;">Tu carrito está vacío.</p>
                    <button class="btn btn-primary" onclick="appController.showView('client-catalog')">Explorar Catálogo</button>
                </div>
            `;
            return;
        }

        const total = items.reduce((sum, item) => sum + (parseFloat(item.nPrecio) * parseInt(item.nCantidad)), 0);

        let itemsHtml = "";
        items.forEach(item => {
            const subtotal = parseFloat(item.nPrecio) * parseInt(item.nCantidad);
            itemsHtml += `
                <div class="cart-item">
                    <div class="cart-item-info">
                        <h4>${item.cNombre}</h4>
                        <p style="font-size:0.85rem; color:var(--text-secondary);">Tienda: ${item.cTiendaNombre} | Unitario: $${parseFloat(item.nPrecio).toLocaleString('es-CO')}</p>
                    </div>
                    <div class="cart-item-actions">
                        <div style="font-weight:600; color:var(--success); font-size:1.05rem;">$${subtotal.toLocaleString('es-CO')}</div>
                        <input type="number" min="1" max="${item.nStock}" value="${item.nCantidad}" data-id="${item.nCarritoID}" class="cart-qty-input">
                        <button class="btn btn-danger btn-remove" data-id="${item.nCarritoID}">❌</button>
                    </div>
                </div>
            `;
        });

        let addrOptions = "";
        addresses.forEach(a => {
            addrOptions += `<option value="${a.nDireccionID}">${a.cViaPrincipal} ${a.cNumero} (${a.cMunicipioNombre})</option>`;
        });

        container.innerHTML = `
            <h2>Tu Carrito de Compras</h2>
            <div class="grid-two-cols" style="margin-top:20px;">
                <div class="glass-card">
                    <h3>Productos</h3>
                    <div style="margin-top:15px;">${itemsHtml}</div>
                </div>
                <div>
                    <div class="glass-card" style="margin-bottom:20px;">
                        <h3>Resumen del Pedido</h3>
                        <div style="display:flex; justify-content:space-between; margin: 20px 0; font-size:1.2rem; font-weight:700;">
                            <span>Total:</span>
                            <span style="color:var(--success);">$${total.toLocaleString('es-CO', { minimumFractionDigits: 2 })}</span>
                        </div>
                        
                        <div class="form-group">
                            <label>Dirección de Envío:</label>
                            <select id="checkout-address">${addrOptions}</select>
                            <a style="font-size:0.85rem; color:var(--primary); text-decoration:none; display:block; margin-top:8px; cursor:pointer;" onclick="appController.showView('client-addresses')">➕ Administrar direcciones</a>
                        </div>
                        
                        <div class="form-group">
                            <label>Método de Pago:</label>
                            <select id="checkout-payment">
                                <option value="Tarjeta">Tarjeta de Crédito / Débito</option>
                                <option value="PSE">PSE (Transferencia Bancaria)</option>
                                <option value="Efectivo">Efectivo (Contra Entrega)</option>
                            </select>
                        </div>
                        
                        <button class="btn btn-success" id="btn-checkout" style="width:100%; margin-top:10px;">💳 Proceder al Pago</button>
                    </div>
                </div>
            </div>
        `;

        // Eventos
        container.querySelectorAll(".cart-qty-input").forEach(input => {
            input.addEventListener("change", (e) => {
                const qty = parseInt(e.target.value);
                const cartId = e.target.getAttribute("data-id");
                onUpdateQty(cartId, qty);
            });
        });

        container.querySelectorAll(".btn-remove").forEach(btn => {
            btn.addEventListener("click", (e) => {
                const cartId = e.target.getAttribute("data-id");
                onRemoveItem(cartId);
            });
        });

        container.querySelector("#btn-checkout").addEventListener("click", () => {
            const addrId = container.querySelector("#checkout-address").value;
            const payMethod = container.querySelector("#checkout-payment").value;
            if (!addrId) {
                alert("Debe agregar y seleccionar una dirección de envío.");
                return;
            }
            onCheckout(addrId, payMethod);
        });
    }

    static renderOrders(container, orders, onViewOrderDetails) {
        if (!orders || orders.length === 0) {
            container.innerHTML = `
                <h2>Tus Pedidos</h2>
                <div class="glass-card" style="text-align:center; padding: 40px; margin-top:20px;">
                    <p>No has realizado ningún pedido aún.</p>
                </div>
            `;
            return;
        }

        let rowsHtml = "";
        orders.forEach(o => {
            rowsHtml += `
                <tr>
                    <td>#${o.nPedidoID}</td>
                    <td>${new Date(o.dFecha).toLocaleDateString()}</td>
                    <td style="font-weight:600; color:var(--success);">$${parseFloat(o.nTotal).toLocaleString('es-CO')}</td>
                    <td><span style="padding:4px 8px; border-radius:4px; font-weight:600; font-size:0.85rem; background:rgba(249, 226, 175, 0.15); color:var(--warning);">${o.cEstadoNombre}</span></td>
                    <td><button class="btn btn-secondary btn-view-order" data-id="${o.nPedidoID}" style="padding:6px 12px; font-size:0.85rem;">🔍 Ver detalles</button></td>
                </tr>
            `;
        });

        container.innerHTML = `
            <h2>Historial de Pedidos</h2>
            <div class="glass-card" style="margin-top:20px; overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>ID Pedido</th>
                            <th>Fecha</th>
                            <th>Total</th>
                            <th>Estado</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>${rowsHtml}</tbody>
                </table>
            </div>
        `;

        container.querySelectorAll(".btn-view-order").forEach(btn => {
            btn.addEventListener("click", (e) => {
                const id = e.target.getAttribute("data-id");
                onViewOrderDetails(id);
            });
        });
    }

    static renderOrderDetails(dialog, p) {
        dialog.innerHTML = `
            <div class="glass-card" style="max-width:550px; margin: 40px auto; position:relative;">
                <button class="btn btn-secondary" onclick="this.parentElement.parentElement.remove()" style="position:absolute; right:15px; top:15px; padding:6px 10px;">✕</button>
                <h3 style="margin-bottom:15px;">Detalle del Pedido #${p.nPedidoID}</h3>
                <p style="margin-bottom:6px;"><strong>Fecha:</strong> ${new Date(p.dFecha).toLocaleString()}</p>
                <p style="margin-bottom:6px;"><strong>Estado:</strong> <span style="color:var(--warning); font-weight:600;">${p.cEstadoNombre}</span></p>
                <p style="margin-bottom:15px;"><strong>Dirección:</strong> ${p.cViaPrincipal} ${p.cNumero} (${p.cMunicipioNombre})</p>
                
                <h4 style="margin-bottom:10px; border-bottom:1px solid var(--border-color); padding-bottom:5px;">Productos</h4>
                <div id="details-items" style="max-height:200px; overflow-y:auto; margin-bottom:15px;"></div>
                
                <div style="display:flex; justify-content:space-between; font-weight:700; font-size:1.15rem; border-top:1px solid var(--border-color); padding-top:10px;">
                    <span>Total Pagado:</span>
                    <span style="color:var(--success);">$${parseFloat(p.nTotal).toLocaleString('es-CO')}</span>
                </div>
            </div>
        `;

        const list = dialog.querySelector("#details-items");
        p.detalles.forEach(d => {
            const sub = parseFloat(d.nPrecioUnitario) * parseInt(d.nCantidad);
            list.innerHTML += `
                <div style="display:flex; justify-content:space-between; margin-bottom:10px; font-size:0.9rem;">
                    <div>
                        <strong>${d.cNombre}</strong> (x${d.nCantidad})<br>
                        <span style="font-size:0.8rem; color:var(--text-secondary);">Tienda: ${d.cTiendaNombre}</span>
                    </div>
                    <div>$${sub.toLocaleString('es-CO')}</div>
                </div>
            `;
        });
    }

    static renderAddresses(container, addresses, depts, onAddAddress, onRemoveAddress) {
        let rowsHtml = "";
        addresses.forEach(a => {
            rowsHtml += `
                <tr>
                    <td>${a.cViaPrincipal}</td>
                    <td>${a.cNumero}</td>
                    <td>${a.cDetalle || '-'}</td>
                    <td>${a.cMunicipioNombre} (${a.cDepartamentoNombre})</td>
                    <td><button class="btn btn-danger btn-remove-addr" data-id="${a.nDireccionID}" style="padding:6px 10px;">🗑️</button></td>
                </tr>
            `;
        });

        let deptOptions = `<option value="">Seleccione Departamento</option>`;
        depts.forEach(d => {
            deptOptions += `<option value="${d.nDepartamentoID}">${d.cNombre}</option>`;
        });

        container.innerHTML = `
            <h2>Tus Direcciones</h2>
            <div class="grid-two-cols" style="margin-top:20px;">
                <div class="glass-card">
                    <h3>Direcciones Registradas</h3>
                    <div style="overflow-x:auto; margin-top:15px;">
                        <table>
                            <thead>
                                <tr>
                                    <th>Vía Principal</th>
                                    <th>Número</th>
                                    <th>Detalles</th>
                                    <th>Municipio</th>
                                    <th>Acciones</th>
                                </tr>
                            </thead>
                            <tbody>${rowsHtml || '<tr><td colspan="5" style="text-align:center;">No tienes direcciones registradas.</td></tr>'}</tbody>
                        </table>
                    </div>
                </div>
                <div class="glass-card">
                    <h3>Registrar Nueva Dirección</h3>
                    <form id="form-address" style="margin-top:15px;">
                        <div class="form-group">
                            <label>Vía Principal:</label>
                            <input type="text" id="addr-via" placeholder="Ej: Calle 45" required>
                        </div>
                        <div class="form-group">
                            <label>Número:</label>
                            <input type="text" id="addr-number" placeholder="Ej: #12-40" required>
                        </div>
                        <div class="form-group">
                            <label>Detalle (Apto, Piso, Oficina):</label>
                            <input type="text" id="addr-detail" placeholder="Ej: Apto 101">
                        </div>
                        <div class="form-group">
                            <label>Departamento:</label>
                            <select id="addr-dept" required>${deptOptions}</select>
                        </div>
                        <div class="form-group">
                            <label>Municipio:</label>
                            <select id="addr-mun" required disabled>
                                <option value="">Seleccione Municipio</option>
                            </select>
                        </div>
                        <button type="submit" class="btn btn-primary" style="width:100%;">Agregar</button>
                    </form>
                </div>
            </div>
        `;

        // Eventos
        const deptSelect = container.querySelector("#addr-dept");
        const munSelect = container.querySelector("#addr-mun");
        
        deptSelect.addEventListener("change", async (e) => {
            const depId = e.target.value;
            if (!depId) {
                munSelect.disabled = true;
                munSelect.innerHTML = `<option value="">Seleccione Municipio</option>`;
                return;
            }
            const muns = await OrderModel.getMunicipiosByDepartamento(depId);
            munSelect.innerHTML = "";
            muns.forEach(m => {
                munSelect.innerHTML += `<option value="${m.nMunicipioID}">${m.cNombre}</option>`;
            });
            munSelect.disabled = false;
        });

        container.querySelector("#form-address").addEventListener("submit", (e) => {
            e.preventDefault();
            const via = container.querySelector("#addr-via").value;
            const num = container.querySelector("#addr-number").value;
            const det = container.querySelector("#addr-detail").value;
            const mun = container.querySelector("#addr-mun").value;
            onAddAddress(via, num, det, mun);
        });

        container.querySelectorAll(".btn-remove-addr").forEach(btn => {
            btn.addEventListener("click", (e) => {
                const id = e.target.closest("button").getAttribute("data-id");
                onRemoveAddress(id);
            });
        });
    }
}
