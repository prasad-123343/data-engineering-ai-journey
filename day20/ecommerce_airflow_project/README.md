# E-Commerce Order Processing Pipeline

## Project Overview

An end-to-end e-commerce order-processing pipeline built using Python, PostgreSQL, and Apache Airflow.

The pipeline extracts order data from a JSON file, validates records, separates valid and rejected orders, stages processing results, and loads the data into PostgreSQL.

The project uses Docker Compose to run Apache Airflow, PostgreSQL, and Redis in a containerized local development environment.

## Technologies Used

- Python
- PostgreSQL 16
- psycopg2
- Apache Airflow 3.1.8
- Airflow TaskFlow API
- Docker and Docker Compose
- Redis
- JSON
- Git and GitHub

## Project Architecture

```text
JSON Input
    |
    v
Airflow DAG
    |
    v
Extract Orders
    |
    v
Validate and Stage Orders
    |
    +----------------------+
    |                      |
    v                      v
Load Valid Orders    Store Rejected Orders
    |                      |
    v                      v
PostgreSQL orders    PostgreSQL rejected_orders
    |
    v
Pipeline Completion Summary
```

## Project Structure

```text
ecommerce_airflow_project/
|
|-- dags/
|   |-- ecommerce_orders_dag.py
|
|-- data/
|   |-- orders.json
|
|-- src/
|   |-- database.py
|   |-- order_pipeline.py
|   |-- __init__.py
|
|-- sql/
|   |-- 01-create-tables.sql
|
|-- init-db/
|   |-- 01-create-project-db.sql
|
|-- Dockerfile
|-- docker-compose.yaml
|-- requirements.txt
|-- .env (not committed)
|-- .gitignore
|-- README.md
```

## Pipeline Features

1. Extracts order records from JSON.
2. Validates order IDs, customer IDs, amounts, and statuses.
3. Separates valid and rejected records.
4. Stores rejected records with rejection reasons.
5. Uses a PostgreSQL staging table.
6. Loads valid and rejected records into separate destination tables.
7. Uses upsert operations to support repeat execution.
8. Logs pipeline execution details.
9. Orchestrates tasks using the Airflow TaskFlow API.
10. Uses task dependencies, daily scheduling, and retry configuration.
11. Runs Airflow services and PostgreSQL using Docker Compose.

## Database Tables

| Table | Purpose |
|---|---|
| `orders` | Stores valid orders |
| `rejected_orders` | Stores rejected orders and rejection reasons |
| `order_pipeline_staging` | Stores staging and validation results |

## Sample Data Results

| Metric | Result |
|---|---:|
| Total orders | 5 |
| Valid orders | 3 |
| Rejected orders | 2 |
| Valid revenue | ₹2,500 |
| Rejection rate | 40% |

## Docker Environment Setup

### Prerequisites

- Docker Desktop
- Docker Compose
- Git
- Windows with WSL2 or a compatible Linux environment

### 1. Configure Environment Variables

Create a local `.env` file using the required configuration variables.

Do not commit `.env` or expose its credentials.

### 2. Build the Airflow Image

```bash
docker compose build
```

### 3. Initialize Airflow

```bash
docker compose up airflow-init
```

### 4. Start Services

```bash
docker compose up -d
```

### 5. Access Airflow

Open:

```text
http://localhost:8080
```

Use the locally configured Airflow administrator credentials.

### 6. Stop Services

```bash
docker compose down
```

## Testing and Verification

The Python/PostgreSQL pipeline was executed and tested.

The Airflow DAG was also executed successfully in a live Docker Compose environment.

### Airflow Runtime Verification

All five DAG tasks completed successfully:

1. `extract_orders_task`
2. `validate_and_stage_orders`
3. `load_valid_orders_task`
4. `load_rejected_orders_task`
5. `pipeline_completion`

### PostgreSQL Verification

Database queries confirmed:

- 3 valid orders in `orders`.
- 2 rejected orders in `rejected_orders`.
- Total valid-order revenue of ₹2,500.
- Rejected order 304: Missing customer ID.
- Rejected order 305: Amount must be greater than zero.

## Current Limitations and Future Improvements

- Staging records are not yet isolated by batch ID or Airflow run ID.
- Add automated data-quality tests.
- Improve pipeline monitoring and alerting.
- Integrate dbt for downstream transformations.
- Improve production secrets management and deployment configuration.

## Learning Outcomes

- Python-based data extraction and validation.
- PostgreSQL database integration.
- Data-quality and rejection handling.
- Staging-table design.
- Idempotent database loading.
- Airflow DAG orchestration and task dependencies.
- Docker-based application deployment.
- PostgreSQL verification and pipeline testing.grep -n -i -E 'live|docker|compose|limitations|batch ID|Airflow DAG' README.md
