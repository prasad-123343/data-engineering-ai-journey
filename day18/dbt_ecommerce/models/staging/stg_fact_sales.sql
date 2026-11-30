SELECT
    sale_id,
    order_id,
    customer_key,
    product_key,
    quantity,
    unit_price,
    sale_date,
    date_key

FROM {{ source('warehouse', 'fact_sales') }}
