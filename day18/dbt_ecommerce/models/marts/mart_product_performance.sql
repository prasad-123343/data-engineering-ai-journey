SELECT
    product_key,
    product_id,
    product_name,
    category,
    total_sales_records,
    total_orders,
    total_units_sold,
    total_revenue,
    average_unit_price,

    RANK() OVER (
        ORDER BY total_revenue DESC
    ) AS revenue_rank

FROM {{ ref('int_product_sales') }}
