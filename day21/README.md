# Day 21 — Apache Airflow and dbt Integration

## 1. Project Overview

This project demonstrates the integration of **Apache Airflow and dbt (Data Build Tool)** to build and orchestrate an end-to-end e-commerce data transformation pipeline.

Apache Airflow is responsible for workflow orchestration, task dependencies, scheduling, retries, and failure management.

dbt is responsible for SQL-based data transformations, model dependencies, and data-quality testing.

The project uses a dedicated PostgreSQL database, a separate dbt execution container, and an existing Airflow environment connected through SSH public-key authentication.

The objective is to demonstrate how modern data engineering teams separate workflow orchestration from data transformation while maintaining reliable and testable data pipelines.

---

## 2. Project Objectives

- Understand the difference between orchestration and transformation.
- Integrate Apache Airflow with dbt.
- Execute dbt commands from Airflow.
- Build staging, intermediate, and mart data models.
- Implement data-quality tests using dbt.
- Configure SSH-based communication between containers.
- Implement Airflow task dependencies.
- Test failure propagation and retry mechanisms.
- Document the complete pipeline architecture and execution results.

---

## 3. Technology Stack

| Technology | Version / Purpose |
|---|---|
| Apache Airflow | 3.1.8 |
| dbt Core | 1.12.8 |
| dbt-postgres | 1.11.0 |
| PostgreSQL | 16 |
| Python | 3.12 |
| Docker | Containerization |
| Docker Compose | Container orchestration |
| SSHOperator | Airflow-to-dbt communication |
| Paramiko | SSH connectivity |
| dbt_utils | Additional dbt testing utilities |
| Git | Version control |
| GitHub | Project repository |

---

## 4. Project Architecture

The project uses three independent execution responsibilities:

1. **Apache Airflow:** Orchestrates the pipeline and manages task execution.
2. **dbt container:** Executes dbt commands and transformations.
3. **PostgreSQL container:** Stores raw datasets and transformed analytical tables.

### Architecture Flow

```text
             CSV DATASETS
                  |
                  v
          PostgreSQL 16
          Day21 Database
                  |
                  v
             Raw Tables
                  |
                  |
       +----------------------+
       |   Apache Airflow     |
       |                      |
       |  dbt_debug           |
       |      |               |
       |      v               |
       |  dbt_build           |
       +----------+-----------+
                  |
             SSHOperator
          SSH Public Key
                  |
                  v
          Dedicated dbt
             Container
                  |
                  v
             dbt Core
                  |
          dbt Transformations
                  |
        +---------+----------+
        |         |          |
        v         v          v
     Staging  Intermediate  Marts
        |         |          |
        +---------+----------+
                  |
                  v
        Analytical PostgreSQL
              Models
                  |
                  v
           dbt Data Tests
```

### Separation of Responsibilities

**Airflow**
- Controls execution order.
- Starts dbt commands.
- Monitors task status.
- Handles retries.
- Detects task failures.

**dbt**
- Executes SQL transformations.
- Manages model dependencies.
- Creates analytical models.
- Runs data-quality tests.

**PostgreSQL**
- Stores raw e-commerce data.
- Stores transformed analytical models.
- Provides the database backend for dbt.

---

## 5. Dedicated Day21 Environment

Day21 uses an independent project environment.

| Component | Configuration |
|---|---|
| Database container | day21_postgres |
| Database name | day21_analytics_db |
| Database user | day21_user |
| PostgreSQL port | 5433 on host, 5432 inside container |
| dbt container | day21_dbt |
| dbt project | ecommerce_dbt |
| dbt profile | ecommerce_dbt |
| dbt schema | analytics |

The database is separate from the Day20 e-commerce Airflow pipeline database.

The dbt project is mounted inside the dedicated dbt container.

The dbt profile is mounted read-only.

Database credentials are supplied using environment variables rather than being embedded in SQL models.

---

## 6. Project Directory Structure

```text
day21/
│
├── data/
│   ├── orders.csv
│   ├── customers.csv
│   └── products.csv
│
├── dags/
│   └── dbt_ecommerce_pipeline.py
│
├── dbt_profiles/
│   └── profiles.yml
│
├── ecommerce_dbt/
│   ├── models/
│   │   ├── staging/
│   │   │   ├── sources.yml
│   │   │   ├── schema.yml
│   │   │   ├── stg_orders.sql
│   │   │   ├── stg_customers.sql
│   │   │   └── stg_products.sql
│   │   │
│   │   ├── intermediate/
│   │   │   └── int_orders_enriched.sql
│   │   │
│   │   └── marts/
│   │       ├── fct_orders.sql
│   │       ├── dim_customers.sql
│   │       ├── dim_products.sql
│   │       ├── mart_sales_by_category.sql
│   │       └── schema.yml
│   │
│   ├── dbt_project.yml
│   ├── packages.yml
│   └── package-lock.yml
│
├── sql/
│   └── 01_create_raw_tables.sql
│
├── ssh/
│   ├── authorized_keys
│   ├── dbt-ssh-wrapper.sh
│   └── entrypoint.sh
│
├── Dockerfile.dbt
├── docker-compose.yml
└── README.md
```

Note: Generated directories such as `.venv`, `target`, `logs`, and local credentials are excluded from version control.

---

## 7. Source Datasets

Three CSV datasets were used.

### Orders

File: `orders.csv`

Contains e-commerce order information, including:
- Order ID
- Customer ID
- Product ID
- Quantity
- Unit price
- Order status

Total records: 10

### Customers

File: `customers.csv`

Contains customer information, including:
- Customer ID
- Customer name
- Email
- City

Total records: 6

### Products

File: `products.csv`

Contains product information, including:
- Product ID
- Product name
- Category
- Price

Total records: 6

### Data Quality Scenarios

The datasets intentionally contain records that allow data-quality and transformation logic to be demonstrated.

Examples:
- An order with a zero unit price.
- An order with a missing customer ID.
- Text values requiring standardization.

Total source records: 22.

---

## 8. Raw PostgreSQL Tables

The CSV datasets were loaded into the dedicated Day21 PostgreSQL database.

Three raw tables were created:

| Table | Records |
|---|---:|
| raw_orders | 10 |
| raw_customers | 6 |
| raw_products | 6 |
| **Total** | **22** |

SQL setup file:

`sql/01_create_raw_tables.sql`

The raw tables act as the source layer for dbt transformations.

---

## 9. dbt Project Configuration

The dbt project is named:

`ecommerce_dbt`

The project uses the PostgreSQL adapter.

### dbt_project.yml

The model materializations are configured as follows:

| Model Layer | Materialization |
|---|---|
| Staging | View |
| Intermediate | View |
| Marts | Table |

### packages.yml

The project includes:

`dbt-labs/dbt_utils` version `1.3.0`

Dependencies were installed using:

```bash
dbt deps
```

### dbt Profile

The dbt profile defines:
- PostgreSQL adapter.
- Database connection details.
- Target schema.
- Environment-based password configuration.

The profile is mounted read-only inside the dbt container.

---

## 10. dbt Transformation Layers

The dbt project follows a layered transformation architecture.

### A. Staging Layer

The staging layer performs initial cleaning and standardization.

**stg_orders**
- Trims identifiers.
- Converts empty customer identifiers to NULL.
- Calculates order amount using quantity multiplied by unit price.
- Standardizes order status to lowercase.

**stg_customers**
- Trims customer identifiers.
- Standardizes customer names and city values.
- Converts email addresses to lowercase.

**stg_products**
- Trims product identifiers and names.
- Standardizes product categories to lowercase.

Staging models create reusable, cleaned representations of the raw source data.

### B. Intermediate Layer

Model:

`int_orders_enriched`

This model joins:
- stg_orders
- stg_customers
- stg_products

It creates an enriched order dataset.

A LEFT JOIN is used so that orders with missing customer information are retained instead of being discarded.

### C. Marts Layer

Four analytical models are created.

**fct_orders**
- Order-level fact table.
- Contains enriched order information.
- Supports order and revenue analysis.

**dim_customers**
- Customer dimension.
- Provides customer attributes for analytical queries.

**dim_products**
- Product dimension.
- Provides product and category attributes.

**mart_sales_by_category**
- Aggregates sales by product category.
- Provides total orders, quantity, and revenue metrics.

---

## 11. dbt Data Quality Testing

Data-quality checks were implemented using dbt schema tests and dbt_utils.

Tests include:

- Unique identifiers.
- Not-null constraints.
- Accepted numeric ranges.
- Required order attributes.
- Unique customer and product attributes.
- Valid category-level analytical outputs.

### Test Results

All 35 dbt data tests passed.

The tests validate the quality and reliability of the transformed analytical models.

---

## 12. Airflow Integration Using SSHOperator

Airflow communicates with the dedicated dbt container using SSH public-key authentication.

### SSH Connection

Airflow connection ID:

`day21_dbt_ssh`

Connection configuration:

| Parameter | Value |
|---|---|
| Connection Type | SSH |
| Host | day21_dbt |
| Port | 22 |
| Username | dbtuser |
| Authentication | SSH private key |
| Key path inside Airflow | /run/secrets/day21_dbt_key |

Password-based SSH authentication is disabled in the dbt container.

The private key is mounted into the Airflow worker as a read-only file.

### Why SSHOperator?

SSHOperator allows Airflow to execute commands on a separate remote execution environment.

This keeps dbt execution independent from the Airflow Python environment.

The dbt package does not need to be installed inside the Airflow image.

---

## 13. Airflow DAG Implementation

DAG ID:

`day21_ecommerce_dbt_pipeline`

DAG file:

`dags/dbt_ecommerce_pipeline.py`

The DAG contains two tasks.

### Task 1: dbt_debug

Command:

```bash
cd /dbt/ecommerce_dbt &&
dbt debug --profiles-dir /home/dbtuser/.dbt
```

Purpose:
- Validate the dbt project.
- Validate the dbt profile.
- Verify PostgreSQL connectivity.
- Confirm that the execution environment is configured correctly.

### Task 2: dbt_build

Command:

```bash
cd /dbt/ecommerce_dbt &&
dbt build --profiles-dir /home/dbtuser/.dbt
```

Purpose:
- Execute dbt models.
- Build analytical tables and views.
- Execute data-quality tests.
- Report the final execution status.

### Task Dependency

```python
dbt_debug >> dbt_build
```

The build task executes only after the debug task succeeds.

### Retry Configuration

The production DAG uses:

```python
default_args = {
    "owner": "data-engineering",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}
```

This allows Airflow to retry a failed task once after one minute.

---

## 14. Pipeline Execution Results

The production Airflow DAG was triggered successfully.

Both tasks completed successfully.

| Airflow Task | Result |
|---|---|
| dbt_debug | Success |
| dbt_build | Success |

### dbt Build Summary

| Metric | Result |
|---|---:|
| View models | 4 |
| Table models | 4 |
| Total models | 8 |
| Data tests | 35 |
| Successful operations | 43 |
| Warnings | 0 |
| Errors | 0 |
| Skipped | 0 |

### Final dbt Output

```text
Completed successfully

PASS=43
WARN=0
ERROR=0
SKIP=0
NO-OP=0
REUSED=0
TOTAL=43
```

All eight models were successfully created, and all 35 data-quality tests passed.

---

## 15. Failure Handling and Retry Verification

A separate temporary Airflow DAG was created to verify failure handling.

Temporary DAG ID:

`day21_dbt_failure_test`

Task ID:

`intentional_dbt_failure`

The task executed the following command remotely:

```bash
echo 'Simulating dbt failure'; exit 1
```

This command intentionally returned a non-zero exit code.

### Observed Behaviour

1. Airflow established the SSH connection.
2. Public-key authentication succeeded.
3. The remote command executed.
4. The command returned exit status 1.
5. SSHOperator raised an AirflowException.
6. Airflow retried the task once.
7. The task entered the Failed state after the retry.

### Verified Log Evidence

```text
Authentication (publickey) successful!

Running command:
echo 'Simulating dbt failure'; exit 1

Simulating dbt failure

AirflowException:
SSH operator error: exit status = 1
```

The Airflow interface showed Try Number 2, confirming the initial attempt and one retry.

The temporary failure-test DAG was removed after verification.

The production DAG and dbt models were not modified during this test.

---

## 16. Security and Configuration Practices

The project follows several basic security practices:

- SSH public-key authentication.
- SSH password authentication disabled.
- Database passwords supplied through environment variables.
- Private SSH keys excluded from Git.
- Environment files excluded from Git.
- dbt profile directory mounted read-only.
- Private SSH key mounted read-only inside the Airflow worker.
- Separate PostgreSQL database for Day21.

Credentials and private keys must never be committed to the public GitHub repository.

---

## 17. Key Learning Outcomes

Through this project, I gained practical experience with:

1. Apache Airflow orchestration.
2. dbt Core and PostgreSQL integration.
3. dbt project structure and configuration.
4. Source definitions and model dependencies.
5. Staging, intermediate, and mart transformations.
6. SQL-based data modeling.
7. dbt schema tests and data-quality validation.
8. Airflow SSHOperator.
9. SSH public-key authentication.
10. Docker networking between independent services.
11. Airflow task dependencies.
12. Remote dbt execution.
13. Failure propagation.
14. Airflow retry mechanisms.
15. Pipeline execution monitoring and documentation.

---

## 18. Interview Explanation

### Project Summary

"I implemented an e-commerce analytics pipeline integrating Apache Airflow with dbt.

I used Airflow for workflow orchestration and a separate dbt container for SQL transformations. The source datasets were loaded into a dedicated PostgreSQL database.

I developed staging, intermediate, and mart models using dbt. I implemented data-quality tests to validate the transformed data.

I integrated Airflow and dbt using SSHOperator with public-key authentication. The Airflow DAG first executes dbt debug and then dbt build through task dependencies.

The production pipeline successfully executed eight dbt models and passed all 35 data-quality tests.

I also tested failure handling by simulating a remote command failure and verified that Airflow detected the non-zero exit code and retried the task once.

This project helped me understand how orchestration, transformation, testing, and failure management work together in a practical data engineering pipeline."

---

## 19. Final Project Status

| Component | Status |
|---|---|
| Dedicated Day21 PostgreSQL | Completed |
| Raw data loading | Completed |
| dbt project setup | Completed |
| Staging models | Completed |
| Intermediate model | Completed |
| Mart models | Completed |
| dbt data-quality tests | Completed |
| Dedicated dbt container | Completed |
| SSH authentication | Verified |
| Airflow SSH connection | Verified |
| Airflow production DAG | Successful |
| dbt build | Successful |
| Failure handling | Verified |
| Retry behaviour | Verified |
| README documentation | Prepared |

---

## 20. Conclusion

Day 21 successfully demonstrates the integration of Apache Airflow and dbt in an e-commerce data engineering workflow.

A dedicated PostgreSQL database and dbt execution container were used to keep the Day21 transformation environment independent from the Day20 pipeline.

Airflow successfully orchestrated dbt execution through SSHOperator.

The production pipeline completed all 43 dbt operations successfully, including eight model builds and 35 data-quality tests.

Failure propagation and retry behaviour were independently tested using a temporary Airflow DAG.

This project demonstrates practical understanding of data transformation, orchestration, container communication, testing, and pipeline reliability.

**Day 21: Apache Airflow + dbt Integration — Practical Implementation Completed.**