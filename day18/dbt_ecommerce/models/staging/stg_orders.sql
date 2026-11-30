SELECT
    order_id,
    customer_id,
    order_amount,
    LOWER(TRIM(order_status)) AS order_status,
    created_at
FROM {{ source('ecommerce', 'orders') }}
