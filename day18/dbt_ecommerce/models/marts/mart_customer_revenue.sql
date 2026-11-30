SELECT
    customers.customer_id,
    customers.customer_name,
    customers.email,

    sales.total_orders,
    sales.completed_orders,
    sales.cancelled_orders,
    sales.completed_revenue,
    sales.average_completed_order_value

FROM {{ ref('stg_customers') }} AS customers

LEFT JOIN {{ ref('int_customer_sales') }} AS sales
    ON customers.customer_id = sales.customer_id