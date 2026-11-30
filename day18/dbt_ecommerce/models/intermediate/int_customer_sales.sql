SELECT
    customer_id,

    COUNT(*) AS total_orders,

    COUNT(*) FILTER (
        WHERE order_status = 'completed'
    ) AS completed_orders,

    COUNT(*) FILTER (
        WHERE order_status = 'cancelled'
    ) AS cancelled_orders,

    SUM(
        CASE
            WHEN order_status = 'completed'
            THEN order_amount
            ELSE 0
        END
    ) AS completed_revenue,

    AVG(
        CASE
            WHEN order_status = 'completed'
            THEN order_amount
        END
    ) AS average_completed_order_value

FROM {{ ref('stg_orders') }}

GROUP BY customer_id
