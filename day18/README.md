# Day 18 — E-commerce Sales Analytics with dbt and PostgreSQL

## 1. Project Overview

This project builds an analytics transformation pipeline using **dbt Core and PostgreSQL**.

It transforms existing e-commerce source and warehouse data into clean, reusable, analytics-ready models using a layered architecture:

- Staging
- Intermediate
- Marts

The project demonstrates SQL transformations, model dependencies, source management, data quality testing, and automatically generated documentation.

## 2. Architecture

```text
PostgreSQL Source Tables
          |
          v
    Staging Models
          |
          v
 Intermediate Models
          |
          v
      Marts
          |
          v
 Business Analytics
```

The project contains two analytical branches:

**Customer analytics**
- Customer and order sources
- Customer and order staging models
- Customer sales intermediate model
- Customer revenue mart

**Product analytics**
- Product and sales fact sources
- Product and sales staging models
- Product sales intermediate model
- Product performance mart

## 3. Technologies Used

- Python 3.13.5
- dbt Core 1.12.7
- dbt-postgres 1.11.0
- PostgreSQL 18.4
- SQL
- YAML
- Visual Studio Code
- Git and GitHub

## 4. Source Tables

| Source | Schema | Table |
|---|---|---|
| Ecommerce | staging | customers |
| Ecommerce | staging | orders |
| Warehouse | public | dim_products |
| Warehouse | public | fact_sales |

These tables are declared as dbt sources. dbt reads and transforms them; it does not ingest the original data.

## 5. dbt Models

### Staging

- `stg_customers`
- `stg_orders`
- `stg_products`
- `stg_fact_sales`

Responsibilities:
- Standardize column values
- Trim unnecessary whitespace
- Normalize text fields
- Provide consistent source representations

### Intermediate

- `int_customer_sales`
- `int_product_sales`

Responsibilities:
- Aggregate customer order metrics
- Calculate completed-order revenue
- Calculate product sales metrics
- Prepare reusable business logic

### Marts

- `mart_customer_revenue`
- `mart_product_performance`

Responsibilities:
- Provide customer-level revenue analytics
- Provide product-level performance analytics
- Calculate product revenue rankings
- Deliver analytics-ready datasets

## 6. Data Quality

The project includes:

- Unique tests
- Not-null tests
- Relationship tests
- A singular SQL test named `assert_valid_sales`

The singular test checks for invalid sales records, including non-positive quantities and negative unit prices.

## 7. Execution Instructions

Activate the project's Python virtual environment and navigate to the dbt project directory.

Run the following commands:

```bash
dbt debug
dbt parse
dbt run
dbt test
dbt build
dbt docs generate
dbt docs serve --port 8081
```

The documentation website can be accessed locally at:

`http://localhost:8081`

## 8. Build Results

The complete project build was successfully executed.

| Metric | Result |
|---|---:|
| Models | 8 |
| Data tests | 23 |
| Successful operations | 31 |
| Warnings | 0 |
| Errors | 0 |
| Skipped operations | 0 |

Final dbt result:

`PASS=31 WARN=0 ERROR=0 SKIP=0 TOTAL=31`

## 9. Documentation and Lineage

Generated dbt documentation provides:

- Model descriptions
- Source information
- Database catalog information
- Model dependencies
- Interactive lineage graph

The lineage graph confirms the source-to-staging-to-intermediate-to-mart dependencies for both analytics branches.

## 10. Key Learning Outcomes

- Building modular dbt projects
- Defining and referencing sources
- Using `ref()` to manage model dependencies
- Organizing staging, intermediate, and mart layers
- Writing SQL transformations
- Implementing generic and singular data tests
- Executing dbt build workflows
- Generating documentation and exploring lineage

## 11. Project Configuration

- dbt project: `dbt_ecommerce`
- Target database: `data_analytics`
- Target schema: `dbt_day18`
- Adapter: PostgreSQL
- Materialization: Views

This project uses a dedicated dbt schema to keep its generated models separate from the existing source and warehouse tables.