with source_data as (

    select *
    from {{ source('ecommerce', 'raw_orders') }}

),

cleaned_data as (

    select
        trim(order_id) as order_id,
        nullif(trim(customer_id), '') as customer_id,
        trim(product_id) as product_id,
        order_date,
        quantity,
        unit_price,
        quantity * unit_price as order_amount,
        lower(trim(status)) as status

    from source_data

)

select *
from cleaned_data
