from fastapi import FastAPI, HTTPException
from database import get_connection, crear_tabla, subir_csv

app = FastAPI()

crear_tabla()
subir_csv()

@app.get("/")
def inicio():
    return {"mensaje": "API inmobiliaria funcionando"}

@app.get("/propiedades")
def get_propiedades(tipo: str | None = None, estado: str | None = None):
    query = "SELECT * FROM propiedades"
    parametros: list[str] = []
    condiciones: list[str] = []

    if tipo is not None:
        condiciones.append("LOWER(tipo) = ?")
        parametros.append(tipo.lower())

    if estado is not None:
        condiciones.append("LOWER(estado) = ?")
        parametros.append(estado.lower())

    if condiciones:
        query += " WHERE " + " AND ".join(condiciones)

    conn = get_connection()
    try:
        cursor = conn.execute(query, parametros)
        filas = cursor.fetchall()
        return [dict(fila) for fila in filas]
    finally:
        conn.close()

@app.get("/propiedades/{id_propiedad}")
def obtener_propiedad(id_propiedad: int):
    conn = get_connection()
    try:
        cursor = conn.execute("SELECT * FROM propiedades WHERE id = ?", (id_propiedad, ))
        fila = cursor.fetchone()
        if fila is None: 
            raise HTTPException(status_code=404, detail="Propiedad no encontrada")
        return dict(fila)
    finally: 
        conn.close()
