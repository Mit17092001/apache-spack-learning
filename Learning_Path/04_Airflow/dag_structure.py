from airflow import DAG
from airflow.operators.empty import EmptyOperator
from datetime import datetime

"""
Understanding DAG Structure & Dependencies
------------------------------------------
This is a 'Skeleton' DAG. It doesn't perform heavy work, 
but shows how tasks are linked together.
"""

with DAG(
    dag_id='learning_dag_structure',
    start_date=datetime(2026, 1, 1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    # 1. Define Tasks (Operators)
    start = EmptyOperator(task_id='start')
    
    extract_api = EmptyOperator(task_id='extract_from_api')
    extract_db = EmptyOperator(task_id='extract_from_db')
    
    transform = EmptyOperator(task_id='transform_data')
    
    load_warehouse = EmptyOperator(task_id='load_to_bigquery')
    load_dashboard = EmptyOperator(task_id='refresh_tableau')
    
    end = EmptyOperator(task_id='end')

    # 2. Define Dependencies (The Flow)
    
    # Run start, then extract from two sources in parallel
    start >> [extract_api, extract_db]
    
    # After extracts are done, run transform
    [extract_api, extract_db] >> transform
    
    # After transform, load to warehouse and then refresh dashboard
    transform >> load_warehouse >> load_dashboard >> end

    """
    Visual Flow:
    (Start) -> [API, DB] -> (Transform) -> (Warehouse) -> (Dashboard) -> (End)
    """
