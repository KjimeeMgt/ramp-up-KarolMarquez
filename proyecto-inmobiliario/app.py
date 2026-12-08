from fastapi import FastAPI
from database import get_connection, crear_tabla, subir_csv

app = FastAPI()

crear_tabla()
subir_csv()

@app.get("/")
def inicio():
    return {"mensaje": "API inmobiliaria funcionando"}

@app.get("/propiedades")
def get_propiedades():
    conn = get_connection()
    filas = conn.execute("SELECT * FROM propiedades").fetchall()
    propiedades = [dict(fila) for fila in filas]
    conn.close()
    return propiedades