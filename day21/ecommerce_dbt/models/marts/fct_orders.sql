with enriched_orders as (

    select *
    from {{ ref('int_orders_enriched') }}

),

final as (

    select
        order_id,
        customer_id,
        customer_name,
        email,
        city,
        product_id,
        product_name,
        category,
        order_date,
        quantity,
        unit_price,
        order_amount,
        status

    from enriched_orders

)

select *
from final