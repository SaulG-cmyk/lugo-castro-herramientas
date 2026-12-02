# Lugo Castro Herramientas — Sistema web

Sitio para **Lugo Castro Herramientas S.A. de C.V.**, distribuidor de herramienta profesional, abrasivos, medición y maquinaria en México.

**Sitio desplegado:** https://luar.pythonanywhere.com/

El proyecto incluye un **frontend** (HTML/CSS/JS sin frameworks) y un **backend** en Flask + SQLite para productos, cotizaciones y panel de administración.

## Estructura

```
frontend/                 Sitio web
├── index.html            Inicio
├── catalogo.html         Catálogo de productos
├── marcas.html           Marcas distribuidas
├── catalogos.html        Biblioteca de catálogos PDF
├── cotizar.html          Cotizador
├── contacto.html         Contacto
├── login.html            Acceso administrador
├── admin.html            Panel de cotizaciones
├── css/estilos.css       Sistema de diseño
├── js/main.js            Datos, carrito, filtros y llamadas a API
└── assets/               Logos y portadas de catálogo

backend/                  API y base de datos
├── app.py                Servidor Flask y endpoints
├── database.py           Crea esquema e importa productos/marcas
├── requirements.txt      Dependencias Python
├── .env.example          Variables de entorno
└── README.md             Instrucciones del backend

Proyecto/                 Definición del proyecto
Logos/, LogosLugo/        Logos originales
Catalogos/                PDFs (no versionados; ver nota)
```

## Ejecutar con backend (recomendado)

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python database.py
python app.py
```

Abre `http://127.0.0.1:5000/`.

- Admin: `http://127.0.0.1:5000/login`
- Usuario por defecto: `admin`
- Contraseña por defecto: `LugoCastro2026` (cambiar con `ADMIN_PASSWORD`).

## Ejecutar solo frontend (estático)

```powershell
python -m http.server 8000
```

Abre `http://localhost:8000/frontend/`. En este modo no funcionan las cotizaciones por API ni el panel admin.

## Nota sobre los catálogos PDF

La carpeta `Catalogos/` está en `.gitignore` porque pesa ~865 MB y uno de los archivos supera el límite de 100 MB de GitHub. Para probar los enlaces a PDF:

1. Descarga la carpeta `Catalogos/` desde el Drive/OneDrive del equipo.
2. Colócala en la raíz del repositorio, junto a `frontend/`.
3. Conserva los nombres de archivo; las rutas están definidas en `frontend/js/main.js`.

## Trabajo en equipo

- `main` se mantiene estable.
- Crear una rama por cambio: `git switch -c feature/nombre-cambio`.
- Abrir un pull request antes de integrar.
- No subir `*.zip`, `tmp/`, `.env`, `backend/database.db` ni la carpeta `Catalogos/`.

## Pendientes principales

- Cargar lista real de productos, precios, SKU y fotografías.
- Enviar correo de confirmación de cotización al cliente y aviso a ventas.
- Habilitar formulario de contacto con backend.
- Cambiar credenciales por defecto, definir `SECRET_KEY` fija y desplegar con WSGI + HTTPS.
- Definir hosting (Neubox es PHP; Flask requiere servicio compatible con Python).
- Aviso de privacidad, términos y datos de contacto definitivos.

Más detalles en `frontend/README.md` y `backend/README.md`.
