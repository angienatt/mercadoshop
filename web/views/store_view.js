class StoreView {
    static renderDashboard(container, store, products, orders, onSaveStoreInfo) {
        container.innerHTML = `
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 20px;">
                <h2>Panel de Tienda: ${store.cNombre}</h2>
            </div>
            
            <div class="grid-two-cols">
                <div class="glass-card">
                    <h3>Información de la Tienda</h3>
                    <form id="form-store-info" style="margin-top:15px;">
                        <div class="form-group">
                            <label>Nombre Comercial:</label>
                            <input type="text" id="store-name" value="${store.cNombre}" required>
                        </div>
                        <div class="form-group">
                            <label>Descripción:</label>
                            <textarea id="store-desc" rows="4" required>${store.cDescripcion || ''}</textarea>
                        </div>
                        <button type="submit" class="btn btn-primary">💾 Guardar Cambios</button>
                    </form>
                </div>
                <div>
                    <div class="glass-card" style="margin-bottom:20px;">
                        <h3>Métricas Rápidas</h3>
                        <div style="display:flex; flex-direction:column; gap:15px; margin-top:15px;">
                            <div style="display:flex; justify-content:space-between; border-bottom:1px solid var(--border-color); padding-bottom:10px;">
                                <span>Productos Activos:</span>
                                <strong style="color:var(--primary); font-size:1.2rem;">${products.length}</strong>
                            </div>
                            <div style="display:flex; justify-content:space-between; padding-bottom:5px;">
                                <span>Pedidos Recibidos:</span>
                                <strong style="color:var(--success); font-size:1.2rem;">${orders.length}</strong>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        `;

        container.querySelector("#form-store-info").addEventListener("submit", (e) => {
            e.preventDefault();
            const name = container.querySelector("#store-name").value;
            const desc = container.querySelector("#store-desc").value;
            onSaveStoreInfo(name, desc);
        });
    }

    static renderProducts(container, products, categories, onSaveProduct, onDeleteProduct) {
        let rowsHtml = "";
        products.forEach(p => {
            rowsHtml += `
                <tr>
                    <td>#${p.nProductoID}</td>
                    <td>${p.cNombre}</td>
                    <td>$${parseFloat(p.nPrecio).toLocaleString('es-CO')}</td>
                    <td><span style="font-weight:600; color:${p.nStock <= 5 ? 'var(--danger)' : 'var(--text-primary)'}">${p.nStock}</span></td>
                    <td>${p.cCategoriaNombre}</td>
                    <td>
                        <button class="btn btn-secondary btn-edit-prod" data-id="${p.nProductoID}" style="padding:6px 10px;">✏️</button>
                        <button class="btn btn-danger btn-delete-prod" data-id="${p.nProductoID}" style="padding:6px 10px;">🗑️</button>
                    </td>
                </tr>
            `;
        });

        let catOptions = `<option value="">Seleccione Categoría</option>`;
        categories.forEach(c => {
            catOptions += `<option value="${c.nCategoriaID}">${c.cNombre}</option>`;
        });

        container.innerHTML = `
            <h2>Inventario de Productos</h2>
            <div class="grid-two-cols" style="margin-top:20px;">
                <div class="glass-card">
                    <h3>Mis Productos</h3>
                    <div style="overflow-x:auto; margin-top:15px;">
                        <table>
                            <thead>
                                <tr>
                                    <th>ID</th>
                                    <th>Nombre</th>
                                    <th>Precio</th>
                                    <th>Stock</th>
                                    <th>Categoría</th>
                                    <th>Acciones</th>
                                </tr>
                            </thead>
                            <tbody>${rowsHtml || '<tr><td colspan="6" style="text-align:center;">No tienes productos registrados.</td></tr>'}</tbody>
                        </table>
                    </div>
                </div>
                <div class="glass-card">
                    <h3 id="product-form-title">Registrar Nuevo Producto</h3>
                    <form id="form-product" style="margin-top:15px;">
                        <input type="hidden" id="prod-id" value="">
                        <div class="form-group">
                            <label>Nombre:</label>
                            <input type="text" id="prod-name" required>
                        </div>
                        <div class="form-group">
                            <label>Descripción:</label>
                            <textarea id="prod-desc" rows="3"></textarea>
                        </div>
                        <div class="form-group">
                            <label>Precio Unitario ($):</label>
                            <input type="number" step="0.01" id="prod-price" required>
                        </div>
                        <div class="form-group">
                            <label>Stock Inicial:</label>
                            <input type="number" id="prod-stock" required>
                        </div>
                        <div class="form-group">
                            <label>Categoría:</label>
                            <select id="prod-cat" required>${catOptions}</select>
                        </div>
                        <div style="display:flex; gap:10px;">
                            <button type="submit" class="btn btn-primary" style="flex-grow:1;">Guardar</button>
                            <button type="button" class="btn btn-secondary" id="btn-cancel-edit" style="display:none;">Cancelar</button>
                        </div>
                    </form>
                </div>
            </div>
        `;

        const form = container.querySelector("#form-product");
        const formTitle = container.querySelector("#product-form-title");
        const cancelBtn = container.querySelector("#btn-cancel-edit");

        // Click Editar
        container.querySelectorAll(".btn-edit-prod").forEach(btn => {
            btn.addEventListener("click", (e) => {
                const id = e.target.closest("button").getAttribute("data-id");
                const p = products.find(prod => prod.nProductoID == id);
                if (p) {
                    formTitle.textContent = "Editar Producto";
                    form.querySelector("#prod-id").value = p.nProductoID;
                    form.querySelector("#prod-name").value = p.cNombre;
                    form.querySelector("#prod-desc").value = p.cDescripcion || "";
                    form.querySelector("#prod-price").value = p.nPrecio;
                    form.querySelector("#prod-stock").value = p.nStock;
                    form.querySelector("#prod-cat").value = p.nCategoriaFK;
                    cancelBtn.style.display = "inline-flex";
                }
            });
        });

        cancelBtn.addEventListener("click", () => {
            formTitle.textContent = "Registrar Nuevo Producto";
            form.reset();
            form.querySelector("#prod-id").value = "";
            cancelBtn.style.display = "none";
        });

        // Click Eliminar
        container.querySelectorAll(".btn-delete-prod").forEach(btn => {
            btn.addEventListener("click", (e) => {
                const id = e.target.closest("button").getAttribute("data-id");
                onDeleteProduct(id);
            });
        });

        form.addEventListener("submit", (e) => {
            e.preventDefault();
            const id = form.querySelector("#prod-id").value;
            const payload = {
                cNombre: form.querySelector("#prod-name").value,
                cDescripcion: form.querySelector("#prod-desc").value,
                nPrecio: parseFloat(form.querySelector("#prod-price").value),
                nStock: parseInt(form.querySelector("#prod-stock").value),
                nCategoriaFK: parseInt(form.querySelector("#prod-cat").value)
            };
            onSaveProduct(id ? id : null, payload);
        });
    }

    static renderOrders(container, orders, statuses, onUpdateStatus, onViewOrderDetails) {
        let rowsHtml = "";
        orders.forEach(o => {
            // Generar combo de estados
            let selectHtml = `<select class="order-status-select" data-id="${o.nPedidoID}">`;
            statuses.forEach(s => {
                selectHtml += `<option value="${s.nEstadoPedidoID}" ${s.nEstadoPedidoID == o.nEstadoPedidoFK ? 'selected' : ''}>${s.cNombre}</option>`;
            });
            selectHtml += `</select>`;

            rowsHtml += `
                <tr>
                    <td>#${o.nPedidoID}</td>
                    <td>${o.cNombre} ${o.cApellido}</td>
                    <td>${new Date(o.dFecha).toLocaleDateString()}</td>
                    <td style="font-weight:600; color:var(--success);">$${parseFloat(o.nTotal).toLocaleString('es-CO')}</td>
                    <td>${selectHtml}</td>
                    <td><button class="btn btn-secondary btn-view-order" data-id="${o.nPedidoID}" style="padding:6px 12px; font-size:0.85rem;">🔍 Detalles</button></td>
                </tr>
            `;
        });

        container.innerHTML = `
            <h2>Pedidos Recibidos</h2>
            <div class="glass-card" style="margin-top:20px; overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>ID Pedido</th>
                            <th>Cliente</th>
                            <th>Fecha</th>
                            <th>Total Pedido</th>
                            <th>Estado</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>${rowsHtml || '<tr><td colspan="6" style="text-align:center;">No se han recibido pedidos aún.</td></tr>'}</tbody>
                </table>
            </div>
        `;

        container.querySelectorAll(".order-status-select").forEach(select => {
            select.addEventListener("change", (e) => {
                const id = e.target.getAttribute("data-id");
                const estId = e.target.value;
                onUpdateStatus(id, estId);
            });
        });

        container.querySelectorAll(".btn-view-order").forEach(btn => {
            btn.addEventListener("click", (e) => {
                const id = e.target.getAttribute("data-id");
                onViewOrderDetails(id);
            });
        });
    }
}
