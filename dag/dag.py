from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.providers.google.cloud.operators.datafusion import CloudDataFusionStartPipelineOperator

# 1. Define baseline configurations
default_args = {
    'owner': 'data_engineering',
    'start_date': datetime(2026, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# 2. Instantiate the DAG workflow and schedule
with DAG(
    'gcs_csv_extraction_and_ingestion',
    default_args=default_args,
    schedule_interval='0 10 * * *',      # Runs daily at 10:00 AM UTC
    catchup=False,
) as dag:

    # TASK 1: Run your extraction script via the mounted GCS worker path
    run_extraction_script = BashOperator(
        task_id='run_extract1_script',
        bash_command='python3 /home/airflow/gcs/data/extract1.py',
    )

    # TASK 2: Trigger the Cloud Data Fusion pipeline to ingest the data
    start_fusion_pipeline = CloudDataFusionStartPipelineOperator(
        task_id='start_datafusion_pipeline',
        location='us-central1',                                # Matches your 'dot-usc1' URL string
        instance_name='datafusion-dev',        # Replace with your actual Data Fusion instance name
        pipeline_name='EHR_Batch_Pipeline',             # Enter the exact name of your deployed pipeline
        project_id='project-9f6e9b33-7376-48bf-ad5',   # Matches your active GCP project ID
        deferrable=True,                                # Frees up worker resources while tracking execution
    )

    # 3. Set the execution sequence (Task 1 must finish before Task 2 starts)
    run_extraction_script >> start_fusion_pipeline
