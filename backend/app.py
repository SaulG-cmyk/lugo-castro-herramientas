from flask import (
    Flask, send_from_directory, jsonify,
    request, session, redirect
)
from pathlib import Path
from contextlib import closing
from werkzeug.security import generate_password_hash, check_password_hash
from collections import defaultdict, deque
from email.utils import parseaddr
import hmac
import re
import sqlite3
import secrets
import os
import time

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND = BASE_DIR / "frontend"
CATALOGOS = BASE_DIR / "Catalogos"
DATABASE = BASE_DIR / "backend" / "database.db"

app = Flask(__name__, static_folder=None)

# --- Configuración ---
APP_ENV = os.environ.get("APP_ENV", os.environ.get("FLASK_ENV", "development")).lower()
IS_PROD = APP_ENV == "production"

_secret = os.environ.get("SECRET_KEY", "").strip()
_admin_password = os.environ.get("ADMIN_PASSWORD", "")
_admin_usuario = os.environ.get("ADMIN_USUARIO", "admin").strip() or "admin"

if IS_PROD:
    if not _secret:
        raise RuntimeError("SECRET_KEY es obligatoria en producción")
    if not _admin_password:
        raise RuntimeError("ADMIN_PASSWORD es obligatoria en producción")
else:
    if not _secret:
        _secret = secrets.token_hex(32)
    if not _admin_password:
        _admin_password = "LugoCastro2026"

app.secret_key = _secret
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=IS_PROD or os.environ.get("SESSION_COOKIE_SECURE", "").lower() == "true",
    MAX_CONTENT_LENGTH=32 * 1024,  # 32KB suficiente para cotizaciones JSON
    JSON_SORT_KEYS=False,
)

ADMIN_USUARIO = _admin_usuario
ADMIN_PASSWORD_HASH = generate_password_hash(_admin_password)

# --- Rate limiting simple en memoria (por proceso) ---
_rate_buckets = defaultdict(deque)
_RATE_LIMITS = {
    "login": (10, 15 * 60),        # 10 intentos / 15 min
    "cotizacion": (20, 10 * 60),   # 20 solicitudes / 10 min
    "admin": (120, 60),            # 120 req / min
}


def _client_ip():
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        # tomar el primero; en producción confiar solo si hay proxy conocido
        return forwarded.split(",")[0].strip()[:64]
    return (request.remote_addr or "unknown")[:64]


def rate_limit(bucket, limit=None, window=None):
    if limit is None or window is None:
        limit, window = _RATE_LIMITS.get(bucket, (60, 60))
    now = time.time()
    key = f"{bucket}:{_client_ip()}"
    q = _rate_buckets[key]
    while q and q[0] <= now - window:
        q.popleft()
    if len(q) >= limit:
        return False
    q.append(now)
    # limpieza oportunista
    if len(_rate_buckets) > 5000:
        cutoff = now - 3600
        stale = [k for k, dq in _rate_buckets.items() if not dq or dq[-1] < cutoff]
        for k in stale:
            _rate_buckets.pop(k, None)
    return True


# --- Utilidades ---
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def limpiar_texto(valor, max_len):
    if not isinstance(valor, str):
        return ""
    valor = valor.strip()
    if len(valor) > max_len:
        valor = valor[:max_len]
    return valor


def csrf_token():
    token = session.get("csrf_token")
    if not token:
        token = secrets.token_urlsafe(32)
        session["csrf_token"] = token
    return token


def csrf_valido():
    esperado = session.get("csrf_token", "")
    recibido = request.headers.get("X-CSRF-Token", "")
    if not esperado or not isinstance(recibido, str) or not recibido:
        return False
    return hmac.compare_digest(esperado, recibido)


# --- DB ---
def conectar_db():
    conexion = sqlite3.connect(DATABASE)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


# --- Seguridad ---
@app.before_request
def proteger_administracion():
    ruta = request.path

    if ruta.startswith("/api/admin/"):
        if ruta == "/api/admin/login":
            return None
        if not session.get("administrador"):
            return jsonify({"error": "Debes iniciar sesion"}), 401
        if not rate_limit("admin"):
            return jsonify({"error": "Demasiadas solicitudes"}), 429
        if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
            if not csrf_valido():
                return jsonify({"error": "Token CSRF invalido o ausente"}), 403

    return None


@app.after_request
def cabeceras_seguridad(respuesta):
    if request.path.startswith("/api/admin/"):
        respuesta.headers["Cache-Control"] = "no-store"
    respuesta.headers.setdefault("X-Content-Type-Options", "nosniff")
    respuesta.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    respuesta.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    respuesta.headers.setdefault("Permissions-Policy", "geolocation=(), microphone=(), camera=()")
    # CSP básica; admin/login usan estilos/scripts inline, por eso se permiten.
    respuesta.headers.setdefault(
        "Content-Security-Policy",
        "default-src 'self'; img-src 'self' data: https:; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src 'self' https://fonts.gstatic.com data:; script-src 'self' 'unsafe-inline'; connect-src 'self'; frame-ancestors 'self'; base-uri 'self'; form-action 'self'"
    )
    return respuesta


# --- Auth admin ---
@app.route("/api/admin/login", methods=["POST"])
def login():
    if not rate_limit("login"):
        return jsonify({"error": "Demasiados intentos. Intenta más tarde."}), 429

    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        return jsonify({"error": "Datos invalidos"}), 400

    usuario = datos.get("usuario", "")
    password = datos.get("password", "")
    if not isinstance(usuario, str) or not isinstance(password, str):
        return jsonify({"error": "Datos invalidos"}), 400

    usuario = usuario.strip()[:64]
    if len(password) > 256:
        return jsonify({"error": "Datos invalidos"}), 400

    if usuario == ADMIN_USUARIO and check_password_hash(ADMIN_PASSWORD_HASH, password):
        session.clear()
        session["administrador"] = True
        session["usuario"] = ADMIN_USUARIO
        csrf_token()
        return jsonify({"mensaje": "Sesion iniciada correctamente"})

    return jsonify({"error": "Usuario o contrasena incorrectos"}), 401


@app.route("/api/admin/sesion")
def consultar_sesion():
    return jsonify({
        "autenticado": True,
        "usuario": session.get("usuario", ADMIN_USUARIO),
        "csrfToken": csrf_token(),
    })


@app.route("/api/admin/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"mensaje": "Sesion cerrada correctamente"})


# --- Frontend ---
@app.route("/")
@app.route("/frontend/")
def inicio():
    return send_from_directory(FRONTEND, "index.html")


@app.route("/login")
@app.route("/frontend/login.html")
@app.route("/login.html")
def pagina_login():
    if session.get("administrador"):
        return redirect("/frontend/admin.html")
    respuesta = send_from_directory(FRONTEND, "login.html")
    respuesta.headers["Cache-Control"] = "no-store"
    return respuesta


@app.route("/admin")
@app.route("/admin.html")
@app.route("/frontend/admin.html")
def panel_administrativo():
    if not session.get("administrador"):
        return redirect("/login")
    respuesta = send_from_directory(FRONTEND, "admin.html")
    respuesta.headers["Cache-Control"] = "no-store"
    return respuesta


def servir_frontend(archivo):
    ruta = (FRONTEND / archivo).resolve()
    if FRONTEND.resolve() not in ruta.parents and ruta != FRONTEND.resolve():
        return jsonify({"error": "No encontrado"}), 404
    if ruta == (FRONTEND / "admin.html").resolve():
        return panel_administrativo()
    if ruta == (FRONTEND / "login.html").resolve():
        return pagina_login()
    return send_from_directory(FRONTEND, archivo)


@app.route("/frontend/<path:archivo>")
def archivos_frontend(archivo):
    return servir_frontend(archivo)


@app.route("/Catalogos/<path:archivo>")
def catalogos(archivo):
    ruta = (CATALOGOS / archivo).resolve()
    if CATALOGOS.resolve() not in ruta.parents:
        return jsonify({"error": "No encontrado"}), 404
    return send_from_directory(CATALOGOS, archivo)


@app.route("/<path:archivo>")
def archivos(archivo):
    return servir_frontend(archivo)


# --- API pública ---
@app.route("/api/estado")
def estado():
    return jsonify({"estado": "OK"})


@app.route("/api/productos")
def productos():
    with closing(conectar_db()) as conexion:
        registros = conexion.execute("""
            SELECT p.id, p.nombre, p.categoria AS cat, m.nombre AS marca,
                   p.precio, p.icono, p.destacado
            FROM productos p
            INNER JOIN marcas m ON p.marca_id = m.id
            ORDER BY p.id
        """).fetchall()
    return jsonify([dict(r) for r in registros])


@app.route("/api/productos/<int:id>")
def producto(id):
    with closing(conectar_db()) as conexion:
        registro = conexion.execute("""
            SELECT p.id, p.nombre, p.categoria AS cat, m.nombre AS marca,
                   p.precio, p.icono, p.destacado
            FROM productos p
            INNER JOIN marcas m ON p.marca_id = m.id
            WHERE p.id = ?
        """, (id,)).fetchone()
    if registro is None:
        return jsonify({"error": "Producto no encontrado"}), 404
    return jsonify(dict(registro))


@app.route("/api/marcas")
def marcas():
    with closing(conectar_db()) as conexion:
        registros = conexion.execute("""
            SELECT id, nombre FROM marcas ORDER BY nombre
        """).fetchall()
    return jsonify([dict(r) for r in registros])


# --- Cotizaciones ---
@app.route("/api/cotizaciones", methods=["POST"])
def registrar_cotizacion():
    if not rate_limit("cotizacion"):
        return jsonify({"error": "Demasiadas solicitudes. Intenta más tarde."}), 429

    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        return jsonify({"error": "Datos invalidos"}), 400

    nombre = limpiar_texto(datos.get("nombre", ""), 120)
    correo = limpiar_texto(datos.get("correo", ""), 120)
    telefono = limpiar_texto(datos.get("telefono", ""), 40)
    empresa = limpiar_texto(datos.get("empresa", ""), 120)
    mensaje = limpiar_texto(datos.get("mensaje", ""), 2000)
    productos_req = datos.get("productos", [])

    if not nombre or not correo or not telefono:
        return jsonify({"error": "Completa los campos obligatorios"}), 400
    if not EMAIL_RE.match(correo) or "@" not in parseaddr(correo)[1]:
        return jsonify({"error": "Correo invalido"}), 400
    if not isinstance(productos_req, list) or not productos_req:
        return jsonify({"error": "Agrega al menos un producto"}), 400
    if len(productos_req) > 50:
        return jsonify({"error": "Demasiados productos en la cotizacion"}), 400

    conexion = conectar_db()
    try:
        cursor = conexion.cursor()
        cursor.execute("""
            INSERT INTO cotizaciones (nombre, empresa, correo, telefono, mensaje)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, empresa, correo, telefono, mensaje))
        cotizacion_id = cursor.lastrowid
        total = 0

        for item in productos_req:
            if not isinstance(item, dict):
                raise ValueError("Producto invalido")
            pid = item.get("id")
            cantidad = item.get("cantidad")
            if type(pid) is not int or type(cantidad) is not int:
                raise ValueError("Producto invalido")
            if cantidad <= 0 or cantidad > 9999:
                raise ValueError("Cantidad invalida")

            producto_row = cursor.execute(
                "SELECT id, precio FROM productos WHERE id = ?", (pid,)
            ).fetchone()
            if producto_row is None:
                raise ValueError("Producto no encontrado")

            cursor.execute("""
                INSERT INTO detalle_cotizacion
                (cotizacion_id, producto_id, cantidad, precio_unitario)
                VALUES (?, ?, ?, ?)
            """, (cotizacion_id, producto_row["id"], cantidad, producto_row["precio"]))
            total += producto_row["precio"] * cantidad

        conexion.commit()
        return jsonify({
            "mensaje": "Cotizacion registrada correctamente",
            "folio": cotizacion_id,
            "total": round(total, 2),
        }), 201

    except (ValueError, KeyError, TypeError, OverflowError):
        conexion.rollback()
        return jsonify({"error": "Productos invalidos"}), 400
    except sqlite3.Error:
        conexion.rollback()
        return jsonify({"error": "Error de base de datos"}), 500
    finally:
        conexion.close()


# --- Admin: cotizaciones ---
@app.route("/api/admin/cotizaciones", methods=["GET"])
def consultar_cotizaciones():
    conexion = conectar_db()
    try:
        cotizaciones = conexion.execute("""
            SELECT c.*, COALESCE(SUM(d.cantidad * d.precio_unitario), 0) AS total
            FROM cotizaciones c
            LEFT JOIN detalle_cotizacion d ON c.id = d.cotizacion_id
            GROUP BY c.id
            ORDER BY c.id DESC
        """).fetchall()
        return jsonify([dict(c) for c in cotizaciones])
    finally:
        conexion.close()


@app.route("/api/admin/cotizaciones/<int:folio>/detalle", methods=["GET"])
def consultar_detalle_cotizacion(folio):
    conexion = conectar_db()
    try:
        cotizacion = conexion.execute(
            "SELECT id FROM cotizaciones WHERE id = ?", (folio,)
        ).fetchone()
        if cotizacion is None:
            return jsonify({"error": "Cotizacion no encontrada"}), 404

        detalles = conexion.execute("""
            SELECT p.nombre, m.nombre AS marca, d.cantidad, d.precio_unitario,
                   d.cantidad * d.precio_unitario AS subtotal
            FROM detalle_cotizacion d
            JOIN productos p ON d.producto_id = p.id
            JOIN marcas m ON p.marca_id = m.id
            WHERE d.cotizacion_id = ?
        """, (folio,)).fetchall()
        return jsonify([dict(d) for d in detalles])
    finally:
        conexion.close()


@app.route("/api/admin/cotizaciones/<int:folio>/estado", methods=["PUT"])
def actualizar_estado_cotizacion(folio):
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict):
        return jsonify({"error": "Datos invalidos"}), 400

    estado = datos.get("estado")
    if estado not in ("Pendiente", "Atendida"):
        return jsonify({"error": "Estado no valido"}), 400

    conexion = conectar_db()
    try:
        resultado = conexion.execute(
            "UPDATE cotizaciones SET estado = ? WHERE id = ?",
            (estado, folio),
        )
        if resultado.rowcount == 0:
            return jsonify({"error": "Cotizacion no encontrada"}), 404
        conexion.commit()
        return jsonify({
            "mensaje": "Estado actualizado correctamente",
            "folio": folio,
            "estado": estado,
        })
    finally:
        conexion.close()


if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "").lower() == "true" and not IS_PROD
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")), debug=debug)
