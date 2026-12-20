# E-Commerce Order Processing Pipeline

## Project Overview

An end-to-end e-commerce order-processing pipeline built using Python and PostgreSQL, with an Apache Airflow DAG designed for workflow orchestration.

The pipeline extracts order data from a JSON file, validates records, separates valid and rejected orders, and stores the results in PostgreSQL.

## Technologies Used

- Python 3.13
- PostgreSQL
- pgAdmin
- psycopg2
- Apache Airflow TaskFlow API (DAG design)
- JSON
- Git and GitHub

## Project Architecture

```text
JSON Input
    |
    v
Python Extraction
    |
    v
Data Validation
    |
    +------------------+
    |                  |
    v                  v
Valid Orders      Rejected Orders
    |                  |
    +--------+---------+
             |
             v
    PostgreSQL Staging
             |
       +-----+-----+
       |           |
       v           v
    Orders     Rejected Orders
       |           |
       +-----+-----+
             |
             v
       Pipeline Summary
```

## Project Structure

ecommerce_airflow_project/
|-- dags/
|   |-- ecommerce_orders_dag.py
|-- data/
|   |-- orders.json
|-- dbt/
|-- logs/
|-- src/
    |-- database.py
    |-- order_pipeline.py
    |-- __init__.py

## Pipeline Features

1. Extracts order records from JSON.
2. Validates order IDs, customer IDs, amounts, and statuses.
3. Separates valid and rejected records.
4. Stores rejected records with rejection reasons.
5. Uses PostgreSQL staging.
6. Loads valid and rejected records into separate destination tables.
7. Uses upsert operations to support repeat execution.
8. Logs pipeline execution details.
9. Includes an Airflow DAG design with task dependencies, daily scheduling, and retry configuration.

## Sample Results

| Metric | Result |
|---|---:|
| Total orders | 5 |
| Valid orders | 3 |
| Rejected orders | 2 |
| Valid revenue | ₹2,500 |
| Rejection rate | 40% |

## Execution

Run the Python pipeline from the repository root:

```powershell
python -m day20.ecommerce_airflow_project.src.order_pipeline
```

## Testing

The Python/PostgreSQL pipeline was executed twice.

Database verification confirmed:

- 3 valid orders.
- 2 rejected orders.
- No duplicate order IDs in the destination tables.

The Airflow DAG file passed Python syntax validation.

## Current Limitations

- The Airflow DAG has not yet been executed in a live Airflow environment.
- Staging records are not yet isolated by batch ID or Airflow run ID.
- Airflow runtime testing and monitoring remain future improvements.

## Learning Outcomes

- Python-based data extraction and validation.
- PostgreSQL database integration.
- Data-quality and rejection handling.
- Staging-table design.
- Idempotent database loading.
- Airflow DAG and task-dependency design.
- Pipeline logging and testing.