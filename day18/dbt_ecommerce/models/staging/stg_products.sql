
SELECT
    product_key,
    TRIM(product_id) AS product_id,
    TRIM(product_name) AS product_name,
    TRIM(category) AS category
FROM {{ source('warehouse', 'dim_products') }}
