with orders as (

    select *
    from {{ ref('fct_orders') }}

),

category_sales as (

    select
        category,
        count(*) as total_orders,
        sum(quantity) as total_quantity,
        sum(order_amount) as total_revenue,
        avg(order_amount) as average_order_value

    from orders

    where status = 'completed'

    group by category

)

select *
from category_sales