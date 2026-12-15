SELECT
    *
FROM {{ ref('fct_orders_incremental') }}
WHERE order_amount <= 0