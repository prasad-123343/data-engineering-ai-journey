with orders as (

    select *
    from {{ ref('stg_orders') }}

),

customers as (

    select *
    from {{ ref('stg_customers') }}

),

products as (

    select *
    from {{ ref('stg_products') }}

),

enriched_orders as (

    select
        o.order_id,
        o.customer_id,
        c.customer_name,
        c.email,
        c.city,

        o.product_id,
        p.product_name,
        p.category,

        o.order_date,
        o.quantity,
        o.unit_price,
        o.order_amount,
        o.status

    from orders o

    left join customers c
        on o.customer_id = c.customer_id

    left join products p
        on o.product_id = p.product_id

)

select *
from enriched_orders
