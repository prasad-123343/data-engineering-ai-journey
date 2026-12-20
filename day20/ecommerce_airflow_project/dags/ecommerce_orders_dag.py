import sys
from pathlib import Path
from datetime import timedelta

import pendulum
from airflow.sdk import dag, task


# --------------------------------------------------
# 1. Project Path Configuration
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_DIR))

from src.order_pipeline import extract_orders, validate_orders
from src.database import (
    stage_orders,
    get_staged_orders,
    load_orders,
    load_rejected_orders
)


# --------------------------------------------------
# 2. Airflow DAG Definition
# --------------------------------------------------

@dag(
    dag_id="ecommerce_orders_pipeline",
    description="E-commerce order ingestion and PostgreSQL loading pipeline",
    schedule="@daily",
    start_date=pendulum.datetime(2026, 1, 1, tz="UTC"),
    catchup=False,
    default_args={
        "owner": "data-engineering",
        "retries": 2,
        "retry_delay": timedelta(minutes=5)
    },
    tags=["ecommerce", "postgresql", "day20"]
)
def ecommerce_orders_pipeline():

    # --------------------------------------------------
    # Task 1: Extract Orders
    # --------------------------------------------------

    @task
    def extract_orders_task():

        orders = extract_orders()

        print("Total orders extracted:", len(orders))

        return len(orders)

    # --------------------------------------------------
    # Task 2: Validate and Stage Orders
    # --------------------------------------------------

    @task
    def validate_and_stage_orders():

        orders = extract_orders()

        valid_orders, rejected_orders = validate_orders(orders)

        staged_count = stage_orders(
            valid_orders,
            rejected_orders
        )

        print("Valid orders:", len(valid_orders))
        print("Rejected orders:", len(rejected_orders))
        print("Staged orders:", staged_count)

        return {
            "total_orders": len(orders),
            "valid_count": len(valid_orders),
            "rejected_count": len(rejected_orders),
            "staged_count": staged_count
        }

    # --------------------------------------------------
    # Task 3: Load Valid Orders
    # --------------------------------------------------

    @task
    def load_valid_orders_task():

        rows = get_staged_orders(True)

        valid_orders = [
            {
                "order_id": row[0],
                "customer_id": row[1],
                "amount": row[2],
                "status": row[3]
            }
            for row in rows
        ]

        loaded_count = load_orders(valid_orders)

        print("Valid orders loaded:", loaded_count)

        return loaded_count

    # --------------------------------------------------
    # Task 4: Load Rejected Orders
    # --------------------------------------------------

    @task
    def load_rejected_orders_task():

        rows = get_staged_orders(False)

        rejected_orders = [
            {
                "order": {
                    "order_id": row[0],
                    "customer_id": row[1],
                    "amount": row[2],
                    "status": row[3]
                },
                "reason": row[4]
            }
            for row in rows
        ]

        loaded_count = load_rejected_orders(rejected_orders)

        print("Rejected orders stored:", loaded_count)

        return loaded_count

    # --------------------------------------------------
    # Task 5: Pipeline Completion
    # --------------------------------------------------

    @task
    def pipeline_completion(
        processing_summary,
        valid_loaded_count,
        rejected_loaded_count
    ):

        print("\n========== PIPELINE SUMMARY ==========")

        print("Total orders:", processing_summary["total_orders"])
        print("Valid orders:", processing_summary["valid_count"])
        print("Rejected orders:", processing_summary["rejected_count"])
        print("Staged orders:", processing_summary["staged_count"])
        print("Valid orders loaded:", valid_loaded_count)
        print("Rejected orders stored:", rejected_loaded_count)

        print("E-commerce pipeline completed successfully.")

    # --------------------------------------------------
    # 3. Task Dependencies
    # --------------------------------------------------

    extraction_result = extract_orders_task()

    processing_result = validate_and_stage_orders()

    valid_result = load_valid_orders_task()

    rejected_result = load_rejected_orders_task()

    # Extraction must finish before validation and staging
    extraction_result >> processing_result

    # Both loading tasks must wait for staging
    processing_result >> [valid_result, rejected_result]

    # Completion must wait for both loading tasks
    pipeline_completion(
    processing_result,
    valid_result,
    rejected_result
)


# --------------------------------------------------
# 4. Register DAG
# --------------------------------------------------

ecommerce_orders_pipeline()
