with source_data as (

    select *
    from {{ source('ecommerce', 'raw_products') }}

),

cleaned_data as (

    select
        trim(product_id) as product_id,
        trim(product_name) as product_name,
        lower(trim(category)) as category,
        unit_price

    from source_data

)

select *
from cleaned_data
