from datetime import datetime
try:
    from airflow import DAG
    from airflow.operators.bash import BashOperator
    with DAG("enterprise_lakehouse", start_date=datetime(2025,1,1), schedule="@daily", catchup=False) as dag:
        generate = BashOperator(task_id="generate_data", bash_command="python -m src.generate_data")
        pipeline = BashOperator(task_id="run_pipeline", bash_command="python -m src.pipeline")
        generate >> pipeline
except ImportError:
    dag = None
