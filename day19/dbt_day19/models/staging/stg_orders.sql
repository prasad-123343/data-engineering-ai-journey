SELECT
    CAST(order_id AS INTEGER) AS order_id,
    CAST(customer_id AS INTEGER) AS customer_id,
    CAST(order_amount AS NUMERIC(10,2)) AS order_amount,
    {{ clean_order_status('order_status') }} AS order_status,
    CAST(customer_segment AS VARCHAR(50)) AS customer_segment,
    CAST(created_at AS TIMESTAMP) AS created_at,
    CAST(updated_at AS TIMESTAMP) AS updated_at

FROM {{ ref('raw_orders') }} 