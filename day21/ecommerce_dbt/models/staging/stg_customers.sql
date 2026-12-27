with source_data as (

    select *
    from {{ source('ecommerce', 'raw_customers') }}

),

cleaned_data as (

    select
        trim(customer_id) as customer_id,
        trim(customer_name) as customer_name,
        lower(trim(email)) as email,
        trim(city) as city,
        signup_date

    from source_data

)

select *
from cleaned_data
