from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

# Simple script to simulate a data check
def check_data_quality():
    print("Checking for missing values in processed data...")
    # In a real scenario, you'd use Spark or SQL here to validate data
    return True

# 1. Define the DAG
default_args = {
    'owner': 'data_engineer',
    'start_date': datetime(2026, 3, 12),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'data_engineering_pipeline',
    default_args=default_args,
    description='A simple end-to-end data pipeline',
    schedule_interval='@daily',
    catchup=False,
) as dag:

    # 2. Define the Tasks
    
    # Task 1: Generate Raw Data
    generate_data_task = BashOperator(
        task_id='generate_raw_data',
        bash_command='python3 /home/creole/Mit/Apache\ spark/scripts/generate_data.py',
    )

    # Task 2: Process Data with Spark
    spark_process_task = BashOperator(
        task_id='pyspark_transformation',
        bash_command='python3 /home/creole/Mit/Apache\ spark/scripts/spark_transform.py',
    )

    # Task 3: Quality Check
    quality_check_task = PythonOperator(
        task_id='data_quality_check',
        python_callable=check_data_quality,
    )

    # 3. Set Dependencies (The Workflow)
    generate_data_task >> spark_process_task >> quality_check_task
