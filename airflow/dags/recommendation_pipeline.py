from datetime import datetime
from airflow import DAG
from airflow.operators.empty import EmptyOperator

default_args = {
    "owner": "student",
    "start_date": datetime(2025, 1, 1),
}

with DAG(
    dag_id="recommendation_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    catchup=False,
) as dag:

    read_kafka = EmptyOperator(task_id="read_kafka")
    join_orders = EmptyOperator(task_id="join_orders")
    write_targets = EmptyOperator(task_id="write_targets")

    read_kafka >> join_orders >> write_targets


