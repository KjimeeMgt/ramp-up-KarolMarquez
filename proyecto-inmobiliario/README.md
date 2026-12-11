# API inmobiliaria

API para gestionar propiedades inmobiliarias (casas, lotes y departamentos), construida con ***FastAPI** y **SQLite**. Al arrancar, carga los datos iniciales desde 'propiedades.csv' y lo expone mediante endpoints, incluyendo un resumen calculado desde la base de datos. 

## Requisitos

- Python 3.11 o superior

## Instalación

1. Crear el entorno virtual: 
```bash
python -m venv venv
```

2. Activarlo: 
```bash
# Windows (PowerShell)
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

3. Instalar las dependencias: 
```bash
pip install fastapi uvicorn
```
## Cómo correrlo 

Desde la carpeta del proyecto, con el entorno virtual activo: 
```bash
uvicorn app:app --reload
```
- API: http://localhost:8000
- Documentación interactiva: https://localhost:8000/docs

Al arrancar se crea el archivo 'propiedades.db' y se carga 'propiedades.csv' solo si la tabla está vacía.

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | `/propiedades` | Crea una propiedad |
| GET | `/propiedades` | Lista todas; filtros opcionales `?tipo=` y `?estado=` |
| GET | `/propiedades/{id}` | Detalle de una propiedad (404 si no existe) |
| GET | `/propiedades/resumen` | Total, precio promedio y conteo por tipo y por estado |

## Ejemplos con curl 

Listar todas las propiedades: 
```bash
curl http://localhost:8000/propiedades
```

Filtrar por tipo y estado:
```bash
curl "http://localhost:8000/propiedades?tipo=casa&estado=disponible"
```

Detalle de una propiedad:
```bash
curl http://localhost:8000/propiedades/3
```

Resumen:

```bash
curl http://localhost:8000/propiedades/resumen
```

Crear una propiedad:

```bash
curl -X POST http://localhost:8000/propiedades \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Casa Prueba", "tipo": "casa", "precio": 150000, "superficie_m2": 95, "ciudad": "Queretaro", "estado": "disponible"}'
```

## Estructura del proyecto

```
proyecto-inmobiliario/
├── app.py            # Endpoints de FastAPI
├── database.py       # Conexión a SQLite, creación de tabla y carga del CSV
├── propiedades.csv   # Datos iniciales
└── README.md
```
