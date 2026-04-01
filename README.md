# dbt-educacion-chile

Pipeline de datos académicos construido con dbt Core y DuckDB.

## Descripción

Pipeline de transformación de datos que modela el rendimiento académico
de estudiantes usando arquitectura de 3 capas (staging, intermediate, marts).
Incluye tests de calidad de datos y documentación automática con lineage graph.

## Arquitectura
```
seeds/estudiantes.csv
       ↓
stg_estudiantes        → limpieza y cálculo de estado aprobado/reprobado
       ↓
int_rendimiento_por_carrera → agregaciones por carrera y sede
       ↓
fct_rendimiento        → tabla de hechos con métricas enriquecidas
```

## Stack tecnológico

- dbt Core 1.11
- DuckDB
- Python 3.11

## Cómo ejecutar el proyecto

### 1. Clonar el repositorio
```
git clone https://github.com/mapariz/dbt-educacion-chile.git
cd dbt-educacion-chile
```

### 2. Crear entorno virtual e instalar dependencias
```
py -3.11 -m venv venv_dbt
venv_dbt\Scripts\activate
pip install dbt-core dbt-duckdb
```

### 3. Ejecutar el pipeline
```
dbt seed        # carga los datos CSV
dbt run         # ejecuta los modelos
dbt test        # valida la calidad de los datos
dbt docs serve  # abre la documentación en el navegador
```

## Modelos

| Modelo | Capa | Descripción |
|--------|------|-------------|
| stg_estudiantes | Staging | Datos limpios con estado aprobado/reprobado |
| int_rendimiento_por_carrera | Intermediate | Promedio y conteos por carrera y sede |
| fct_rendimiento | Marts | Tabla de hechos con métricas enriquecidas |

## Tests de calidad

8 tests automatizados que validan: unicidad de IDs, campos no nulos
y valores aceptados en columnas categóricas.

## Autor

Marco Apariz — [linkedin.com/in/mapariz](https://linkedin.com/in/mapariz)