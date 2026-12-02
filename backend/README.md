# Backend (Flask) — Lugo Castro Herramientas

## Requisitos

- Python 3.10+
- Carpeta `frontend/` y `Catalogos/` en la raíz del proyecto

## Instalación

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edita `.env` y define al menos `SECRET_KEY` y `ADMIN_PASSWORD`.

## Base de datos

Crea la base de datos desde los productos/marcas definidos en `frontend/js/main.js`:

```powershell
python database.py
```

Esto genera `backend/database.db` (no se versiona).

## Ejecutar en desarrollo

```powershell
$env:APP_ENV="development"
python app.py
```

Abre `http://127.0.0.1:5000/`.

## Ejecutar en producción

Define variables de entorno (no uses `.env` commiteado):

- `APP_ENV=production`
- `SECRET_KEY=` valor largo y aleatorio
- `ADMIN_USUARIO=` usuario admin
- `ADMIN_PASSWORD=` contraseña fuerte
- `SESSION_COOKIE_SECURE=true` (cuando esté detrás de HTTPS)

Ejecuta con Waitress (WSGI):

```powershell
waitress-serve --listen=0.0.0.0:5000 app:app
```

Coloca el servicio detrás de HTTPS (Nginx, Caddy, IIS/ARR o el proxy del proveedor).

## Seguridad incluida

- Contraseñas admin hasheadas con Werkzeug; credenciales por variables de entorno.
- Sesiones HttpOnly, SameSite=Lax, Secure en producción/HTTPS.
- Token CSRF para operaciones admin mutantes (`X-CSRF-Token`).
- Rate limiting básico en memoria para login, cotizaciones y API admin.
- Validación de campos, límites de longitud/cantidad y `MAX_CONTENT_LENGTH`.
- Cabeceras de seguridad (CSP básica, nosniff, frame, referrer, permissions policy).
- `database.db` y `.env` ignorados por Git.

## Notas

- El rate limit en memoria es por proceso; con múltiples workers usa un store compartido (Redis).
- Si despliegas en hosting PHP (ej. Neubox), Flask no corre ahí directamente: usa un servicio con Python o adapta el backend.
- Los PDF se sirven desde `Catalogos/` en la raíz del repo.
