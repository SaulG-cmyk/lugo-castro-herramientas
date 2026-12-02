
from flask import (
    Flask, send_from_directory, jsonify,
    request, session, redirect
)
from pathlib import Path
from contextlib import closing
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import secrets
import os

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND = BASE_DIR / "frontend"
CATALOGOS = BASE_DIR / "Catalogos"
DATABASE = BASE_DIR / "backend" / "database.db"

app = Flask(__name__, static_folder=None)

# Configuracion de sesiones
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Strict"
)

# Credenciales del administrador para pruebas locales
ADMIN_USUARIO = "admin"
ADMIN_PASSWORD_HASH = generate_password_hash(
    os.environ.get("ADMIN_PASSWORD", "LugoCastro2026")
)


# Conexion con SQLite
def conectar_db():
    conexion = sqlite3.connect(DATABASE)
    conexion.row_factory = sqlite3.Row
    conexion.execute("PRAGMA foreign_keys = ON")
    return conexion


# Proteccion de rutas administrativas
@app.before_request
def proteger_administracion():

    ruta = request.path

    if ruta.startswith("/api/admin/"):

        if ruta == "/api/admin/login":
            return None

        if not session.get("administrador"):
            return jsonify({
                "error": "Debes iniciar sesion"
            }), 401

    return None


# Inicio de sesion
@app.route("/api/admin/login", methods=["POST"])
def login():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "Datos invalidos"
        }), 400

    usuario = datos.get("usuario", "")
    password = datos.get("password", "")

    if not isinstance(usuario, str) or not isinstance(password, str):
        return jsonify({
            "error": "Datos invalidos"
        }), 400

    if (
        usuario == ADMIN_USUARIO
        and check_password_hash(ADMIN_PASSWORD_HASH, password)
    ):

        session.clear()
        session["administrador"] = True

        return jsonify({
            "mensaje": "Sesion iniciada correctamente"
        })

    return jsonify({
        "error": "Usuario o contrasena incorrectos"
    }), 401


# Consultar sesion
@app.route("/api/admin/sesion")
def consultar_sesion():

    return jsonify({
        "autenticado": True,
        "usuario": ADMIN_USUARIO
    })


# Cerrar sesion
@app.route("/api/admin/logout", methods=["POST"])
def logout():

    session.clear()

    return jsonify({
        "mensaje": "Sesion cerrada correctamente"
    })


# Rutas del frontend
@app.route("/")
@app.route("/frontend/")
def inicio():
    return send_from_directory(FRONTEND, "index.html")


# Pagina de inicio de sesion
@app.route("/login")
@app.route("/frontend/login.html")
@app.route("/login.html")
def pagina_login():

    if session.get("administrador"):
        return redirect("/frontend/admin.html")

    return send_from_directory(FRONTEND, "login.html")


# Panel administrativo protegido
@app.route("/admin")
@app.route("/admin.html")
@app.route("/frontend/admin.html")
def panel_administrativo():

    if not session.get("administrador"):
        return redirect("/login")

    respuesta = send_from_directory(FRONTEND, "admin.html")
    respuesta.headers["Cache-Control"] = "no-store"

    return respuesta


# Servir archivos del frontend
def servir_frontend(archivo):

    ruta = (FRONTEND / archivo).resolve()

    if ruta == (FRONTEND / "admin.html").resolve():
        return panel_administrativo()

    return send_from_directory(FRONTEND, archivo)


@app.route("/frontend/<path:archivo>")
def archivos_frontend(archivo):
    return servir_frontend(archivo)


@app.route("/Catalogos/<path:archivo>")
def catalogos(archivo):
    return send_from_directory(CATALOGOS, archivo)


# Estado del servidor
@app.route("/api/estado")
def estado():

    return jsonify({
        "proyecto": "Lugo Castro Herramientas",
        "backend": "Funcionando",
        "estado": "OK"
    })


# Consultar todos los productos
@app.route("/api/productos")
def productos():

    with closing(conectar_db()) as conexion:

        registros = conexion.execute("""
            SELECT
                p.id,
                p.nombre,
                p.categoria AS cat,
                m.nombre AS marca,
                p.precio,
                p.icono,
                p.destacado
            FROM productos p
            INNER JOIN marcas m
            ON p.marca_id = m.id
            ORDER BY p.id
        """).fetchall()

    return jsonify([dict(r) for r in registros])


# Consultar un producto por ID
@app.route("/api/productos/<int:id>")
def producto(id):

    with closing(conectar_db()) as conexion:

        registro = conexion.execute("""
            SELECT
                p.id,
                p.nombre,
                p.categoria AS cat,
                m.nombre AS marca,
                p.precio,
                p.icono,
                p.destacado
            FROM productos p
            INNER JOIN marcas m
            ON p.marca_id = m.id
            WHERE p.id = ?
        """, (id,)).fetchone()

    if registro is None:

        return jsonify({
            "error": "Producto no encontrado"
        }), 404

    return jsonify(dict(registro))


# Consultar todas las marcas
@app.route("/api/marcas")
def marcas():

    with closing(conectar_db()) as conexion:

        registros = conexion.execute("""
            SELECT id, nombre
            FROM marcas
            ORDER BY nombre
        """).fetchall()

    return jsonify([dict(r) for r in registros])


# Archivos adicionales del frontend
@app.route("/<path:archivo>")
def archivos(archivo):
    return servir_frontend(archivo)


# Registrar una cotizacion
@app.route("/api/cotizaciones", methods=["POST"])
def registrar_cotizacion():

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({"error": "Datos invalidos"}), 400

    campos = ["nombre", "correo", "telefono", "empresa", "mensaje"]

    for campo in campos:

        if not isinstance(datos.get(campo, ""), str):
            return jsonify({"error": "Datos invalidos"}), 400

    nombre = datos.get("nombre", "").strip()
    correo = datos.get("correo", "").strip()
    telefono = datos.get("telefono", "").strip()
    empresa = datos.get("empresa", "").strip()
    mensaje = datos.get("mensaje", "").strip()
    productos = datos.get("productos", [])

    if (
        not nombre
        or not correo
        or not telefono
        or not isinstance(productos, list)
        or not productos
    ):

        return jsonify({
            "error": "Completa los campos obligatorios"
        }), 400

    conexion = conectar_db()

    try:

        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO cotizaciones
            (nombre, empresa, correo, telefono, mensaje)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, empresa, correo, telefono, mensaje))

        cotizacion_id = cursor.lastrowid
        total = 0

        for item in productos:

            cantidad = item["cantidad"]

            if type(cantidad) is not int or cantidad <= 0:
                raise ValueError("Cantidad invalida")

            if type(item["id"]) is not int:
                raise ValueError("Producto invalido")

            producto = cursor.execute("""
                SELECT id, precio FROM productos
                WHERE id = ?
            """, (item["id"],)).fetchone()

            if producto is None:
                raise ValueError("Producto no encontrado")

            cursor.execute("""
                INSERT INTO detalle_cotizacion
                (cotizacion_id, producto_id,
                 cantidad, precio_unitario)
                VALUES (?, ?, ?, ?)
            """, (
                cotizacion_id,
                producto["id"],
                cantidad,
                producto["precio"]
            ))

            total += producto["precio"] * cantidad

        conexion.commit()

        return jsonify({
            "mensaje": "Cotizacion registrada correctamente",
            "folio": cotizacion_id,
            "total": round(total, 2)
        }), 201

    except (ValueError, KeyError, TypeError, OverflowError):

        conexion.rollback()

        return jsonify({
            "error": "Productos invalidos"
        }), 400

    except sqlite3.Error:

        conexion.rollback()

        return jsonify({
            "error": "Error de base de datos"
        }), 500

    finally:
        conexion.close()


# Consultar cotizaciones
@app.route("/api/admin/cotizaciones", methods=["GET"])
def consultar_cotizaciones():

    conexion = conectar_db()

    try:

        cotizaciones = conexion.execute("""
            SELECT
                c.*,
                COALESCE(
                    SUM(d.cantidad * d.precio_unitario), 0
                ) AS total
            FROM cotizaciones c
            LEFT JOIN detalle_cotizacion d
                ON c.id = d.cotizacion_id
            GROUP BY c.id
            ORDER BY c.id DESC
        """).fetchall()

        return jsonify([dict(c) for c in cotizaciones])

    finally:
        conexion.close()


# Consultar detalle de una cotizacion
@app.route(
    "/api/admin/cotizaciones/<int:folio>/detalle",
    methods=["GET"]
)
def consultar_detalle_cotizacion(folio):

    conexion = conectar_db()

    try:

        cotizacion = conexion.execute(
            "SELECT id FROM cotizaciones WHERE id = ?",
            (folio,)
        ).fetchone()

        if cotizacion is None:

            return jsonify({
                "error": "Cotizacion no encontrada"
            }), 404

        detalles = conexion.execute("""
            SELECT
                p.nombre,
                m.nombre AS marca,
                d.cantidad,
                d.precio_unitario,
                d.cantidad * d.precio_unitario AS subtotal
            FROM detalle_cotizacion d
            JOIN productos p ON d.producto_id = p.id
            JOIN marcas m ON p.marca_id = m.id
            WHERE d.cotizacion_id = ?
        """, (folio,)).fetchall()

        return jsonify([dict(d) for d in detalles])

    finally:
        conexion.close()


# Actualizar estado de una cotizacion
@app.route(
    "/api/admin/cotizaciones/<int:folio>/estado",
    methods=["PUT"]
)
def actualizar_estado_cotizacion(folio):

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({"error": "Datos invalidos"}), 400

    estado = datos.get("estado")

    if estado not in ("Pendiente", "Atendida"):

        return jsonify({
            "error": "Estado no valido"
        }), 400

    conexion = conectar_db()

    try:

        resultado = conexion.execute("""
            UPDATE cotizaciones
            SET estado = ?
            WHERE id = ?
        """, (estado, folio))

        if resultado.rowcount == 0:

            return jsonify({
                "error": "Cotizacion no encontrada"
            }), 404

        conexion.commit()

        return jsonify({
            "mensaje": "Estado actualizado correctamente",
            "folio": folio,
            "estado": estado
        })

    finally:
        conexion.close()


# Evitar almacenamiento en cache de datos administrativos
@app.after_request
def proteger_cache(respuesta):

    if request.path.startswith("/api/admin/"):
        respuesta.headers["Cache-Control"] = "no-store"

    return respuesta


# Ejecutar servidor
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
