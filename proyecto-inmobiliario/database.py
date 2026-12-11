import sqlite3
import csv

def get_connection():
    conn = sqlite3.connect("propiedades.db")
    conn.row_factory = sqlite3.Row
    return conn

def crear_tabla():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS propiedades(
            id INTEGER PRIMARY KEY,
            nombre TEXT,
            tipo TEXT,
            precio REAL,
            superficie_m2 REAL,
            ciudad TEXT,
            estado TEXT
        )
""")
    conn.commit()
    conn.close()

def subir_csv():
    conn = get_connection()
    cantidad = conn.execute("SELECT COUNT(*) FROM propiedades").fetchone()[0]
    if cantidad > 0:
        conn.close()
        return
    with open("propiedades.csv", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            conn.execute("INSERT INTO propiedades (id, nombre, tipo, precio, superficie_m2, ciudad, estado) VALUES(?, ?, ?, ?, ?, ?, ?)",
                         (fila["id"], fila["nombre"], fila["tipo"], fila["precio"], fila["superficie_m2"], fila["ciudad"], fila["estado"])
                         )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    crear_tabla()
    subir_csv()