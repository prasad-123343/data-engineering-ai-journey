SELECT
    order_id,
    order_amount
FROM {{ ref('stg_orders') }}