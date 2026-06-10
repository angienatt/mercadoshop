# MercadoShop MVP

Este proyecto es un MVP (Producto Mínimo Viable) de un marketplace local llamado **MercadoShop**, compuesto por tres proyectos independientes pero conectados mediante una API REST:

1. **API Local de Comunicación** (Exclusiva para interactuar con MySQL)
2. **Aplicación de Escritorio** (Panel de control administrativo en Tkinter)
3. **Aplicación Web** (Portal para tiendas y clientes en HTML/CSS/JS puro)

Toda la solución ha sido desarrollada bajo la arquitectura **Modelo Vista Controlador (MVC)** estricta, utilizando **Programación Orientada a Objetos (POO)** y **únicamente herramientas nativas de Python, HTML y JavaScript**, sin el uso de frameworks.

---

## 👩‍💻 Instrucciones Rápidas (Ejecución desde el ZIP)

Si recibiste este proyecto comprimido con la carpeta `venv` incluida, sigue estos pasos para abrirlo fácilmente:

1. **Descomprime el archivo `.zip`** y abre una terminal dentro de esa carpeta (`PROYECTOANGIEFINAL`).
2. **Requisito:** Asegúrate de tener tu servidor MySQL local corriendo en el puerto `3306` con usuario `root` (sin contraseña).
3. **Poblar la base de datos:** (Abre tu terminal y ejecuta)
   ```bash
# macOS / Linux (si usas el venv empaquetado desde Unix)
venv/bin/python3 api/database/seed.py

# Windows (PowerShell / CMD) — evita abrir el archivo con otra app:
# PowerShell:
venv\Scripts\python.exe api\database\seed.py
# CMD:
venv\Scripts\python.exe api\database\seed.py
```
4. **Abrir las aplicaciones** (Cada una en una pestaña nueva de tu terminal):
   ```bash
# macOS / Linux (si usas el venv empaquetado desde Unix)
# Pestaña 1: Levantar el servidor API
venv/bin/python3 api/main.py

# Pestaña 2: Levantar portal web
venv/bin/python3 web/web_server.py

# Pestaña 3: Abrir la aplicación de escritorio
venv/bin/python3 desktop/main.py

# Windows (PowerShell / CMD) — usa el ejecutable del venv:
# PowerShell:
venv\Scripts\python.exe api\main.py
venv\Scripts\python.exe web\web_server.py
venv\Scripts\python.exe desktop\main.py
# CMD (igual):
venv\Scripts\python.exe api\main.py
venv\Scripts\python.exe web\web_server.py
venv\Scripts\python.exe desktop\main.py
```

> [!WARNING]
> **Posible problema con `venv` al cambiar de Mac/PC:**
> Si al ejecutar los comandos te sale un error como `bad interpreter: No such file or directory`, se debe a que la ruta interna de Python cambió al mover la carpeta. Si te pasa, simplemente borra el `venv` y recréalo así:
> ```bash
> # macOS / Linux
> rm -rf venv
> python3 -m venv venv
> venv/bin/pip install -r requirements.txt
>
> # Windows (PowerShell)
> Remove-Item -Recurse -Force venv
> py -3 -m venv venv
> venv\\Scripts\\python.exe -m pip install -r requirements.txt
> ```

---

## Estructura del Proyecto

```
PROYECTOANGIEFINAL/
├── api/                            # API Backend (http.server)
│   ├── config/                     # Configuración de BD
│   ├── controllers/                # Controladores de negocio
│   ├── database/                   # Schema.sql, seed.py y conexión
│   ├── models/                     # Modelos de base de datos
│   └── main.py                     # Ejecutable API (Puerto 5000)
│
├── desktop/                        # Cliente Desktop (Tkinter)
│   ├── controllers/                # Enlaces de eventos y lógica
│   ├── models/                     # Cliente HTTP (urllib)
│   ├── services/                   # Sesión local
│   ├── views/                      # Formularios y grids (Treeview)
│   └── main.py                     # Ejecutable Desktop Admin
│
├── web/                            # Portal Web (Clientes/Tiendas)
│   ├── assets/                     # Estilos (CSS premium) y Scripts core
│   ├── controllers/                # Controladores JS
│   ├── models/                     # Clientes de API REST JS
│   ├── views/                      # Renderizadores dinámicos JS
│   ├── index.html                  # Index principal (SPA)
│   └── web_server.py               # Ejecutable Servidor Web (Puerto 8080)
│
├── venv/                           # Entorno virtual de Python
├── test_api.py                     # Script de validación automatizada E2E
└── requirements.txt                # mysql-connector-python
```

---

## Requisitos Previos

1. **Python 3.12+** instalado.
2. **MySQL Server** en ejecución localmente (por defecto: puerto `3306`, usuario `root`, sin contraseña).

---

## Guía de Configuración e Inicio

### Paso 1: Instalar dependencias y configurar

#### En Windows:
Simplemente haz doble clic sobre el archivo **`install_dependencies.bat`** en la raíz del proyecto. Este script:
1. Detecta automáticamente tu instalación de Python.
2. Crea el entorno virtual `venv`.
3. Instala el conector de MySQL.
4. Inicializa y puebla la base de datos `mercado_shop_db` (asegúrate de que tu servidor MySQL local esté corriendo).

#### En macOS / Linux:
Abre la terminal en la raíz del proyecto y ejecuta:

```bash
# Crear entorno virtual si no existe
python3 -m venv venv

# Instalar conector de MySQL
venv/bin/pip install -r requirements.txt
```

### Paso 2: Configurar y poblar la Base de Datos

El script del seed se encargará de crear y poblar las 20 tablas oficiales (`TDepartamento`, `TMunicipio`, `TDireccion`, etc.).

```bash
# Ejecutar seeding
venv/bin/python3 api/database/seed.py
```

### Paso 3: Ejecutar la API Local

La API actúa como el concentrador de datos. Debe estar corriendo antes de usar la Web o Desktop.

```bash
venv/bin/python3 api/main.py
```
*Se iniciará en:* `http://localhost:5000`

### Paso 4: Ejecutar la Aplicación Web

Levanta el servidor web estático nativo:

```bash
venv/bin/python3 web/web_server.py
```
*Accede desde el navegador:* `http://localhost:8080`

### Paso 5: Ejecutar la Aplicación de Escritorio

Inicia el panel de administración en Tkinter:

```bash
venv/bin/python3 desktop/main.py
```

---

## Cuentas de Prueba Pre-cargadas

Puedes ingresar a los portales utilizando las siguientes credenciales (seeding por defecto):

### 1. Panel Administrativo (Desktop / Tkinter)
- **Rol:** Administrador
- **Correo:** `admin@mercadoshop.com`
- **Contraseña:** `admin123`

### 2. Portal de Tienda (Web / Tiendas)
- **Rol:** Tienda Administrador / Trabajador
- **Correo:** `carlos.sanchez@gmail.com`
- **Contraseña:** `worker123`
- **Tienda asignada:** *SmartTech*

### 3. Portal de Cliente (Web / Clientes)
- **Rol:** Cliente
- **Correo:** `juan.perez@gmail.com`
- **Contraseña:** `client123`
