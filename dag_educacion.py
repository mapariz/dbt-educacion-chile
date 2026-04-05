from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime, timedelta
import pandas as pd
import os

default_args = {
    'owner': 'marco_apariz',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

def extraer_datos():
    data = {
        'id': range(1, 16),
        'nombre': [
            'Ana Soto', 'Luis Pérez', 'María Gómez',
            'Carlos Rojas', 'Paula Vega', 'Diego Muñoz',
            'Sofía Torres', 'Andrés Silva', 'Camila Reyes',
            'Felipe Mora', 'Valentina Cruz', 'Nicolás Fuentes',
            'Isadora Pino', 'Matías Sáez', 'Javiera Espinoza'
        ],
        'carrera': [
            'Administración', 'Informática', 'Contabilidad',
            'Administración', 'Informática', 'Contabilidad',
            'Administración', 'Informática', 'Contabilidad',
            'Administración', 'Informática', 'Contabilidad',
            'Administración', 'Informática', 'Contabilidad'
        ],
        'sede': [
            'Santiago', 'Santiago', 'Viña del Mar',
            'Concepción', 'Santiago', 'Santiago',
            'Viña del Mar', 'Concepción', 'Santiago',
            'Santiago', 'Viña del Mar', 'Concepción',
            'Santiago', 'Santiago', 'Viña del Mar'
        ],
        'nota_final': [
            5.8, 6.2, 4.9, 5.1, 6.8,
            3.9, 5.5, 6.0, 5.3, 4.7,
            6.5, 5.9, 6.1, 5.4, 4.2
        ],
        'anno': [2023] * 15
    }
    df = pd.DataFrame(data)
    output_path = os.path.expanduser('~/airflow-etl-pipeline/data/')
    os.makedirs(output_path, exist_ok=True)
    df.to_csv(output_path + 'estudiantes.csv', index=False)
    print(f"Datos extraídos: {len(df)} registros guardados")

def validar_datos():
    path = os.path.expanduser('~/airflow-etl-pipeline/data/estudiantes.csv')
    df = pd.read_csv(path)
    assert len(df) > 0, "Error: el archivo está vacío"
    assert df['nota_final'].between(1.0, 7.0).all(), "Error: notas fuera de rango"
    assert df['id'].nunique() == len(df), "Error: IDs duplicados"
    print(f"Validación exitosa: {len(df)} registros válidos")

with DAG(
    dag_id='pipeline_educacion',
    default_args=default_args,
    description='Pipeline ETL datos académicos con dbt integrado',
    schedule='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['educacion', 'dbt', 'etl'],
) as dag:

    t1 = PythonOperator(
        task_id='extraer_datos',
        python_callable=extraer_datos,
    )

    t2 = PythonOperator(
        task_id='validar_datos',
        python_callable=validar_datos,
    )

    t3 = BashOperator(
        task_id='ejecutar_dbt',
        bash_command=(
            'cd /mnt/c/Users/mapar/Desktop/dbt-educacion-chile/dbt_educacion && '
            '/mnt/c/Users/mapar/Desktop/dbt-educacion-chile/venv_dbt/Scripts/dbt.exe seed && '
            '/mnt/c/Users/mapar/Desktop/dbt-educacion-chile/venv_dbt/Scripts/dbt.exe run'
        ),
    )

    t4 = BashOperator(
        task_id='notificar_ok',
        bash_command='echo "Pipeline completo con dbt: $(date)"',
    )

    t1 >> t2 >> t3 >> t4
