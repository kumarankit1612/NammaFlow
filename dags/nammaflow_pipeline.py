from datetime import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    "owner": "ankit",
}

dag = DAG(
    dag_id="nammaflow_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
)

silver_task = BashOperator(
    task_id="silver_processing",
    bash_command="""
    cd C:/Users/Ankit/PycharmProjects/NammaFlow &&
    .venv22/Scripts/python.exe src/silver/silver_processor.py
    """,
    dag=dag,
)

gold_task = BashOperator(
    task_id="gold_processing",
    bash_command="""
    cd C:/Users/Ankit/PycharmProjects/NammaFlow &&
    .venv22/Scripts/python.exe src/gold/gold_processor.py
    """,
    dag=dag,
)

silver_task >> gold_task