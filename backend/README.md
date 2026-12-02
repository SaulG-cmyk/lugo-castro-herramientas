# Backend (Flask) — Lugo Castro Herramientas

## Requisitos

- Python 3.10+
- Carpeta `frontend/` y `Catalogos/` en la raíz del proyecto (ver nota más abajo)

## Instalación

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Base de datos

Crea la base de datos desde los productos/marcas definidos en `frontend/js/main.js`:

```powershell
python database.py
```

Esto genera `backend/database.db` (no se versiona).

## Ejecutar en desarrollo

```powershell
python app.py
```

Abre `http://127.0.0.1:5000/`.

## Administrador

- Ruta de acceso: `http://127.0.0.1:5000/login`
- Usuario por defecto: `admin`
- Contraseña por defecto: `LugoCastro2026` (cambiar con la variable `ADMIN_PASSWORD`).

## Nota sobre catálogos PDF

El servidor sirve `/Catalogos/<archivo>` desde la carpeta `Catalogos/` en la raíz del repo. Coloca ahí los PDF descargados del equipo (esta carpeta no está en Git).

## Producción (resumen)

- Define `SECRET_KEY` y `ADMIN_PASSWORD` como variables de entorno.
- No uses el servidor de desarrollo (`app.run`) en producción; usa un WSGI como Waitress/gunicorn.
- Sirve detrás de HTTPS y desactiva modos de depuración.
