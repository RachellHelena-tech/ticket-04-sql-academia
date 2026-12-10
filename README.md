# Ticket 04: Análisis SQL de una academia en línea

Proyecto en Python que crea una pequeña base de datos SQLite de una academia, cruza los cursos con sus inscripciones mediante una consulta SQL y exporta un reporte de ingresos por curso en formato CSV.

## Tabla de contenidos

- [Descripción](#descripción)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Modelo de datos](#modelo-de-datos)
- [Consulta SQL](#consulta-sql)
- [Requisitos](#requisitos)
- [Instalación y uso](#instalación-y-uso)
- [Resultado](#resultado)
- [Tecnologías](#tecnologías)

## Descripción

El script `analisis_academia.py` resuelve el ticket en cinco pasos:

1. Crea (o recrea) la base de datos SQLite `academia.db`.
2. Crea las tablas `cursos` e `inscripciones`.
3. Inserta 4 cursos y 7 inscripciones de ejemplo.
4. Ejecuta una consulta SQL con `INNER JOIN` que toma solo las inscripciones **confirmadas** y calcula, por cada curso, cuántos estudiantes tiene y cuánto ingresó.
5. Guarda el resultado en `reporte_cursos.csv` y lo muestra en la consola.

## Estructura del repositorio

| Archivo | Descripción |
|---|---|
| `analisis_academia.py` | Script principal: crea la base de datos, inserta los datos, ejecuta la consulta y exporta el CSV. |
| `academia.db` | Base de datos SQLite generada por el script (tablas `cursos` e `inscripciones`). |
| `reporte_cursos.csv` | Reporte final con los ingresos por curso. |
| `README.md` | Este documento. |

## Modelo de datos

### Tabla `cursos`

| Columna | Tipo | Descripción |
|---|---|---|
| `curso_id` | INTEGER (PK) | Identificador del curso |
| `nombre` | TEXT | Nombre del curso |
| `categoria` | TEXT | Categoría (Programacion, Datos) |
| `precio` | REAL | Precio del curso |

Datos cargados:

| curso_id | nombre | categoria | precio |
|---|---|---|---|
| 1 | Python desde Cero | Programacion | 50.00 |
| 2 | SQL para Datos | Datos | 65.00 |
| 3 | Excel Avanzado | Datos | 40.00 |
| 4 | Desarrollo Web | Programacion | 80.00 |

### Tabla `inscripciones`

| Columna | Tipo | Descripción |
|---|---|---|
| `inscripcion_id` | INTEGER (PK) | Identificador de la inscripción |
| `curso_id` | INTEGER | Curso al que se inscribió el alumno |
| `nombre_alumno` | TEXT | Nombre del alumno |
| `estado` | TEXT | Confirmado, Pendiente o Cancelado |

Hay 7 inscripciones: 5 confirmadas, 1 pendiente y 1 cancelada.

## Consulta SQL

```sql
SELECT
    c.nombre AS titulo,
    c.categoria,
    COUNT(i.inscripcion_id) AS estudiantes_inscritos,
    SUM(c.precio) AS ingresos_totales
FROM cursos c
INNER JOIN inscripciones i ON c.curso_id = i.curso_id
WHERE i.estado = 'Confirmado'
GROUP BY c.nombre, c.categoria
ORDER BY ingresos_totales DESC;
```

- **`INNER JOIN`** une cada inscripción con su curso.
- **`WHERE i.estado = 'Confirmado'`** descarta las inscripciones pendientes y canceladas.
- **`COUNT`** cuenta los estudiantes confirmados por curso y **`SUM(c.precio)`** suma lo que paga cada uno.
- **`ORDER BY ... DESC`** ordena de mayor a menor ingreso.

Como el filtro y el `INNER JOIN` dejan fuera a los cursos sin inscripciones confirmadas, "Excel Avanzado" (solo tiene una inscripción pendiente) no aparece en el reporte.

## Requisitos

- Python 3.8 o superior
- [pandas](https://pandas.pydata.org/)
- `sqlite3` (incluido en Python)

## Instalación y uso

```bash
# 1. Clonar el repositorio
git clone https://github.com/RachellHelena-tech/ticket-04-sql-academia.git
cd ticket-04-sql-academia

# 2. Instalar la dependencia
pip install pandas

# 3. Ejecutar el análisis
python analisis_academia.py
```

> Cada ejecución borra y vuelve a crear las tablas (`DROP TABLE IF EXISTS`), así que `academia.db` y `reporte_cursos.csv` siempre se regeneran con los mismos datos.

Para explorar la base de datos manualmente:

```bash
sqlite3 academia.db "SELECT * FROM inscripciones;"
```

## Resultado

Salida en consola:

```
Reporte generado con éxito:
              titulo     categoria  estudiantes_inscritos  ingresos_totales
0     SQL para Datos         Datos                      2             130.0
1  Python desde Cero  Programacion                      2             100.0
2     Desarrollo Web  Programacion                      1              80.0
```

Contenido de `reporte_cursos.csv`:

| titulo | categoria | estudiantes_inscritos | ingresos_totales |
|---|---|---|---|
| SQL para Datos | Datos | 2 | 130.0 |
| Python desde Cero | Programacion | 2 | 100.0 |
| Desarrollo Web | Programacion | 1 | 80.0 |

**Conclusión:** "SQL para Datos" es el curso que más ingresos genera (130.0), seguido de "Python desde Cero" (100.0) y "Desarrollo Web" (80.0).

## Tecnologías

- Python
- SQLite
- pandas
