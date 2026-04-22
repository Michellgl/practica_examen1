import sqlite3

DB_NAME = "tramites.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def crear_tablas():
    with conectar() as conn:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS tramites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL,
            nombre TEXT NOT NULL,
            dato TEXT,
            fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        conn.commit()

def insertar_tramite(tipo, nombre, dato):
    with conectar() as conn:
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO tramites (tipo, nombre, dato) VALUES (?, ?, ?)",
            (tipo, nombre, dato)
        )

        conn.commit()

def obtener_tramites():
    with conectar() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT tipo, nombre, dato, fecha 
            FROM tramites 
            ORDER BY fecha DESC
        """)

        return cursor.fetchall()