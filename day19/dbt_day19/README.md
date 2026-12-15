# Day 19 – Advanced dbt Engineering

## Project Overview

This project demonstrates advanced data engineering concepts using **dbt Core, PostgreSQL, SQL, and Jinja**.

The project uses an independent PostgreSQL database and dbt project to practice incremental models, historical data tracking, reusable macros, data quality testing, environment configuration, schema changes, and pipeline reliability.

## Technologies Used

- Python 3.13.5
- dbt Core 1.12.7
- dbt-postgres 1.11.0
- PostgreSQL 18.4
- SQL
- Jinja
- pgAdmin
- VS Code

## Project Structure

```text
dbt_day19/
│
├── analyses/
├── macros/
│   └── clean_order_status.sql
│
├── models/
│   ├── example/
│   │   ├── my_first_dbt_model.sql
│   │   └── my_second_dbt_model.sql
│   │
│   ├── staging/
│   │   └── stg_orders.sql
│   │
│   ├── marts/
│   │   └── fct_orders_incremental.sql
│   │
│   └── schema.yml
│
├── seeds/
│   └── raw_orders.csv
│
├── snapshots/
│   └── orders_snapshot.yml
│
├── tests/
│   └── assert_positive_order_amount.sql
│
├── dbt_project.yml
└── README.md
```

## Database Configuration

This project uses separate development and production PostgreSQL databases.

| Environment | Database | Schema |
|---|---|---|
| Development | `data_engineering_day19` | `dbt_day19` |
| Production | `data_engineering_day19_prod` | `dbt_day19` |

Both connections were verified using `dbt debug`.

The development target was used for the practical exercises. Production model deployment was not performed.

## Data Pipeline

The project follows this data flow:

```text
raw_orders.csv
      |
      v
dbt Seed
      |
      v
raw_orders
      |
      v
stg_orders
      |
      v
fct_orders_incremental
      |
      v
Data Quality Tests
```

A separate snapshot tracks historical changes in order records.

## Concepts Implemented

### 1. Incremental Models

Created `fct_orders_incremental.sql` using:

- `materialized='incremental'`
- `unique_key='order_id'`
- `is_incremental()`
- A three-day lookback window based on `updated_at`

Practiced inserting new orders, updating existing orders, and processing late-updated records.

Verified that duplicate order IDs were not created.

### 2. Data Quality Testing

Implemented dbt schema tests:

- `unique`
- `not_null`

Created a singular SQL test named `assert_positive_order_amount.sql` to identify orders with zero or negative amounts.

All 10 project data tests passed during the successful full build.

### 3. Snapshots and SCD Type 2

Created `orders_snapshot` using:

- Timestamp snapshot strategy
- `order_id` as the unique key
- `updated_at` as the timestamp column

Verified historical versions of order 103.

The snapshot retained the earlier order amount and status while recording the updated version with validity timestamps.

### 4. Jinja Macros

Created a reusable macro:

`macros/clean_order_status.sql`

The macro applies:

```sql
LOWER(TRIM({{ column_name }}))
```

Used it in the staging model to standardize order status values.

### 5. Development and Production Targets

Configured two dbt targets:

- `dev`
- `prod`

Verified both PostgreSQL connections using `dbt debug`.

Kept development and production databases separate.

### 6. Pipeline Reliability and Debugging

Practiced:

- Identifying missing database relations
- Rebuilding missing dbt models
- Fixing a failing `not_null` test
- Rebuilding a missing downstream view
- Running the test suite again to verify recovery

The final development test suite passed.

### 7. Schema Evolution

Added a new source column:

`customer_segment`

Updated the seed CSV, staging model, and incremental model.

Practiced two schema-change configurations:

| Configuration | Observed behavior |
|---|---|
| `fail` | dbt stopped when the source and target schemas differed |
| `append_new_columns` | dbt added the new column successfully |

Verified that historical rows outside the incremental selection initially retained `NULL` values in the new column.

Also studied `sync_all_columns` and `ignore`.

A subsequent full refresh rebuilt the target and populated `customer_segment` for all six current source records.

### 8. Incremental Model Recovery and Full Refresh

Compared the staging source and incremental target to identify data inconsistencies.

Identified:

- Stale values in existing order records.
- A record in the target that was no longer present in the source.
- Missing values in the newly added `customer_segment` column for historical records.

Performed a full refresh in the development environment:

```bash
dbt run --select fct_orders_incremental --full-refresh --target dev
```

Verified that:

- The target was rebuilt from the current source data.
- Stale order values were corrected.
- The deleted source record was no longer present.
- All six current records had populated `customer_segment` values.

This demonstrated how a full refresh can recover an incremental model when historical target data becomes inconsistent.

## Important Commands

Run these commands from the `dbt_day19` project directory.

### Check the connection

```bash
dbt debug --target dev
```

### Load the seed

```bash
dbt seed --select raw_orders --target dev
```

### Rebuild a seed after a schema change

```bash
dbt seed --select raw_orders --full-refresh --target dev
```

### Compile models

```bash
dbt compile --target dev
```

### Run a specific model

```bash
dbt run --select fct_orders_incremental --target dev
```

### Run an incremental model with full refresh

```bash
dbt run --select fct_orders_incremental --full-refresh --target dev
```

This rebuilds the selected incremental model from its complete source query instead of applying its incremental filter. Use it carefully because it can require significant processing resources.

### Run snapshots

```bash
dbt snapshot --target dev
```

### Run data tests

```bash
dbt test --target dev
```

### Run the complete project build

```bash
dbt build --target dev
```

## Full Project Build Verification

The complete project build was successfully executed using:

```bash
dbt build --target dev
```

Recorded build result:

```text
Completed successfully

PASS=16
WARN=0
ERROR=0
SKIP=0
NO-OP=0
REUSED=0
TOTAL=16
```

The successful build executed:

- 1 seed
- 4 models
- 1 snapshot
- 10 data tests

The incremental model recovery was subsequently verified separately using a full-refresh run and SQL queries.

## Key Learnings

Through this project, I gained practical experience with:

- Building incremental dbt models
- Handling updated and late-arriving records
- Tracking historical changes using snapshots
- Writing reusable Jinja macros
- Implementing data quality tests
- Configuring development and production targets
- Debugging failed models and tests
- Handling database schema evolution
- Recovering incremental models using full refresh
- Running and verifying an end-to-end dbt build

## Project Status

**Development build:** Successful

**Data tests:** 10 passed during the successful full build

**Incremental model recovery:** Successfully verified

**Production deployment:** Not performed

This project is part of my 90-day Data Engineering Apprenticeship.