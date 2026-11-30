WITH sales AS (

    SELECT *
    FROM {{ ref('stg_fact_sales') }}

),

products AS (

    SELECT *
    FROM {{ ref('stg_products') }}

)

SELECT
    products.product_key,
    products.product_id,
    products.product_name,
    products.category,

    COUNT(sales.sale_id) AS total_sales_records,

    COUNT(DISTINCT sales.order_id) AS total_orders,

    SUM(sales.quantity) AS total_units_sold,

    SUM(sales.quantity * sales.unit_price) AS total_revenue,

    AVG(sales.unit_price) AS average_unit_price

FROM sales

INNER JOIN products
    ON sales.product_key = products.product_key

GROUP BY
    products.product_key,
    products.product_id,
    products.product_name,
    products.category
