from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection, crear_tabla, subir_csv

app = FastAPI()

crear_tabla()
subir_csv()

class PropiedadNueva(BaseModel):
    nombre: str
    tipo: str
    precio: float
    superficie_m2: float
    ciudad: str
    estado: str

@app.get("/")
def inicio():
    return {"mensaje": "API inmobiliaria funcionando"}

@app.get("/propiedades")
def obtener_propiedades(tipo: str | None = None, estado: str | None = None):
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

@app.get("/propiedades/resumen")
def resumen():
    conn = get_connection()
    try:
        query_1 = conn.execute("SELECT COUNT(*) as total, AVG(precio) as promedio FROM propiedades")
        total_propiedades = query_1.fetchone()
        query_2 = conn.execute("SELECT LOWER(tipo) as tipo, COUNT(*) as cantidad FROM propiedades GROUP BY LOWER(tipo)")
        total_tipo = query_2.fetchall()
        por_tipo = { fila["tipo"]: fila["cantidad"] for fila in total_tipo}
        query_3 = conn.execute("SELECT LOWER(estado) as estado, COUNT(*) as cantidad FROM propiedades GROUP BY LOWER(estado)")
        total_estado = query_3.fetchall()
        por_estado = { fila["estado"]: fila["cantidad"] for fila in total_estado}

        return {
            "total": total_propiedades["total"],
            "promedio": round(total_propiedades["promedio"], 2),
            "por_tipo": por_tipo,
            "por_estado": por_estado
        }
    finally: 
        conn.close()

@app.get("/propiedades/{id_propiedad}")
def obtener_propiedad_id(id_propiedad: int):
    conn = get_connection()
    try:
        cursor = conn.execute("SELECT * FROM propiedades WHERE id = ?", (id_propiedad, ))
        fila = cursor.fetchone()
        if fila is None: 
            raise HTTPException(status_code=404, detail="Propiedad no encontrada")
        return dict(fila)
    finally: 
        conn.close()

@app.post("/propiedades", status_code=201)
def crear_propiedad(propiedad: PropiedadNueva):
    conn = get_connection()

    try:
        cursor = conn.execute("INSERT INTO propiedades (nombre, tipo, precio, superficie_m2, ciudad, estado) VALUES (?, ?, ?, ?, ?, ?)", 
                              (propiedad.nombre, 
                               propiedad.tipo, 
                               propiedad.precio, 
                               propiedad.superficie_m2, 
                               propiedad.ciudad, 
                               propiedad.estado))
        conn.commit()
        nuevo_id = cursor.lastrowid
        return {"id": nuevo_id, **propiedad.model_dump()}
    finally: 
        conn.close()