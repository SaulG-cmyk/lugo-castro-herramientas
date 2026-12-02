
import sqlite3
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE = BASE_DIR / "backend" / "database.db"
JS = BASE_DIR / "frontend" / "js" / "main.js"

conexion = sqlite3.connect(DATABASE)
conexion.execute("PRAGMA foreign_keys = ON")
cursor = conexion.cursor()

cursor.executescript("""
CREATE TABLE IF NOT EXISTS marcas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    marca_id INTEGER NOT NULL,
    precio REAL NOT NULL,
    icono TEXT,
    destacado INTEGER DEFAULT 0,
    FOREIGN KEY (marca_id) REFERENCES marcas(id)
);

CREATE TABLE IF NOT EXISTS cotizaciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    empresa TEXT,
    correo TEXT NOT NULL,
    telefono TEXT,
    mensaje TEXT,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    estado TEXT DEFAULT 'Pendiente'
);

CREATE TABLE IF NOT EXISTS detalle_cotizacion (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cotizacion_id INTEGER NOT NULL,
    producto_id INTEGER NOT NULL,
    cantidad INTEGER NOT NULL CHECK(cantidad > 0),
    precio_unitario REAL NOT NULL,
    FOREIGN KEY (cotizacion_id) REFERENCES cotizaciones(id),
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);
""")

# Importar los productos del frontend
contenido = JS.read_text(encoding="utf-8")

def leer_lista(nombre):
    bloque = re.search(
        rf"const {nombre}\s*=\s*(\[[\s\S]*?\]);",
        contenido
    ).group(1)

    bloque = re.sub(
        r'([{,]\s*)(\w+)\s*:',
        r'\1"\2":',
        bloque
    )

    return json.loads(bloque)

for marca in leer_lista("MARCAS"):
    cursor.execute(
        "INSERT OR IGNORE INTO marcas (nombre) VALUES (?)",
        (marca["nombre"],)
    )

for producto in leer_lista("PRODUCTOS"):
    cursor.execute(
        "INSERT OR IGNORE INTO marcas (nombre) VALUES (?)",
        (producto["marca"],)
    )

    cursor.execute(
        "SELECT id FROM marcas WHERE nombre = ?",
        (producto["marca"],)
    )

    marca_id = cursor.fetchone()[0]

    cursor.execute("""
        INSERT OR IGNORE INTO productos
        (id, nombre, categoria, marca_id, precio, icono, destacado)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        producto["id"],
        producto["nombre"],
        producto["cat"],
        marca_id,
        producto["precio"],
        producto["icono"],
        int(producto["destacado"])
    ))

conexion.commit()

print("Base de datos creada correctamente.")

for tabla in ["marcas", "productos", "cotizaciones",
              "detalle_cotizacion"]:
    cantidad = cursor.execute(
        f"SELECT COUNT(*) FROM {tabla}"
    ).fetchone()[0]
    print(f"{tabla}: {cantidad} registros")

conexion.close()
