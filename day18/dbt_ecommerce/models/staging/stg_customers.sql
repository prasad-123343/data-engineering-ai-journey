SELECT
    customer_id,
    TRIM(customer_name) AS customer_name,
    LOWER(TRIM(email)) AS email
FROM {{ source('ecommerce', 'customers') }}
