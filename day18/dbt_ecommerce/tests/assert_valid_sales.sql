SELECT
    sale_id,
    product_key,
    quantity,
    unit_price

FROM {{ ref('stg_fact_sales') }}

WHERE
    quantity <= 0
    OR unit_price < 0
