
from airflow.sdk import dag, task
import pendulum
from datetime import timedelta
import sys
from pathlib import Path

# Add airflow_project directory to Python import path
PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

# Import reusable processing function
from validate_orders import process_orders


@dag(
    dag_id="ecommerce_pipeline",
    schedule="@daily",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    catchup=False,
    default_args={
        "retries": 2,
        "retry_delay": timedelta(minutes=5)
    },
    tags=["ecommerce", "day20"]
)
def ecommerce_pipeline():

    # Failure notification callback
    def notify_failure(context):
        task_instance = context["task_instance"]
        print(f"ALERT: Task {task_instance.task_id} failed!")

    # Process e-commerce orders
    @task
    def process_ecommerce_orders():
        """Run the reusable e-commerce processing pipeline."""

        orders, valid_orders, rejected_orders = process_orders()

        print("Total Orders:", len(orders))
        print("Valid Orders:", len(valid_orders))
        print("Rejected Orders:", len(rejected_orders))

    # Load validated orders into PostgreSQL
    @task(
        retries=3,
        execution_timeout=timedelta(minutes=10),
        on_failure_callback=notify_failure
    )
    def load_orders():
        print("Loading validated orders into PostgreSQL")

    # Run dbt transformations
    @task
    def run_dbt():
        print("Running dbt transformations")

    # Create task instances
    process = process_ecommerce_orders()
    load = load_orders()
    transform = run_dbt()

    # Define task dependencies
    process >> load >> transform


# Register the DAG
ecommerce_pipeline()
