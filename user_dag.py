# user_dag.py
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from User import user_api

default_args = {
    "owner": "eren yeager",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="user_dag",
    description="ETL: RandomUser API -> S3",
    default_args=default_args,
    start_date=datetime(2025, 9, 6),
    schedule_interval="@daily",   # or "0 6 * * *"
    catchup=False,
    tags=["api", "s3"],
) as dag:

    api_to_s3 = PythonOperator(
        task_id="run_user_etl",
        python_callable=user_api,
    )

    api_to_s3