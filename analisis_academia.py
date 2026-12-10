import sqlite3
import pandas as pd 
# 1. crear una base de datos SQLIte llamada "academia.db" con las tablas "cursos" e "inscripciones" e insertar los datos proporcionados abajo. Asegurarse de que las tablas se creen correctamente y que los datos se inserten sin errores.
conexion = sqlite3.connect("academia.db")
cursor = conexion.cursor()

# 2. Crear las tablas
cursor.execute("DROP TABLE IF EXISTS cursos")
cursor.execute("DROP TABLE IF EXISTS inscripciones")

cursor.execute("""
CREATE TABLE cursos (
    curso_id INTEGER PRIMARY KEY,
    nombre TEXT,
    categoria TEXT,
    precio REAL
)
""")

cursor.execute("""
CREATE TABLE inscripciones (
    inscripcion_id INTEGER PRIMARY KEY,
    curso_id INTEGER,
    nombre_alumno TEXT,
    estado TEXT
)
""")

# 3. Insertar datos
cursos = [
    (1, "Python desde Cero", "Programacion", 50.00),
    (2, "SQL para Datos", "Datos", 65.00),
    (3, "Excel Avanzado", "Datos", 40.00),
    (4, "Desarrollo Web", "Programacion", 80.00)
]
inscripciones = [
    (501, 1, "Maria Lopez", "Confirmado"),
    (502, 2, "Juan Perez", "Confirmado"),
    (503, 2, "Carla Diaz", "Confirmado"),
    (504, 4, "Pedro Gomez", "Cancelado"),
    (505, 1, "Elena Ruiz", "Confirmado"),
    (506, 3, "Luis Soto", "Pendiente"),
    (507, 4, "Ana Castro", "Confirmado")
]
# 4. consulta SQL profesional uniendo amabas tablas con INNER JOIN y filtrar unicamnente las inscripciones cuyo "estado_pago" sea "confirmado" y culcule por cada curso: "titulo", "categoria", "estudiantes_inscritos" (cantidad de inscripciones confirmadas), "ingresos_totales" (suma del precio de las inscripciones confirmadas) y ordenar los resultados de mayor a menor segun "ingresos_totales"
cursor.executemany("INSERT INTO cursos VALUES (?, ?, ?, ?)", cursos)
cursor.executemany("INSERT INTO inscripciones VALUES (?, ?, ?, ?)", inscripciones)
# 5. crear un archivo llamado "reporte_cursos-csv" e imprimir la tabla resultante de la consulta SQL en formato CSV con las columnas: titulo, categoria, estudiantes_inscritos e ingresos_totales
conexion.commit()
# 4. Consulta SQL uniendo ambas tablas y filtrando pagos confirmados
consulta_sql = """
SELECT 
    c.nombre AS titulo,
    c.categoria,
    COUNT(i.inscripcion_id) AS estudiantes_inscritos,
    SUM(c.precio) AS ingresos_totales
FROM cursos c
INNER JOIN inscripciones i ON c.curso_id = i.curso_id
WHERE i.estado = 'Confirmado'
GROUP BY c.nombre, c.categoria
ORDER BY ingresos_totales DESC
"""

# 5. Exportar a CSV e imprimir el resultado en consola
reporte = pd.read_sql_query(consulta_sql, conexion)
reporte.to_csv("reporte_cursos.csv", index=False)

print("Reporte generado con éxito:")
print(reporte)

conexion.close()