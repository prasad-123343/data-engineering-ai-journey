{{
    config(
        materialized='incremental',
        unique_key='order_id',
        on_schema_change='append_new_columns'
    )
}}

SELECT
    order_id,
    customer_id,
    order_amount,
    order_status,
    customer_segment,
    created_at,
    updated_at

FROM {{ ref('stg_orders') }}

{% if is_incremental() %}

WHERE updated_at >= (
    SELECT
        MAX(updated_at) - INTERVAL '3 days'
    FROM {{ this }}
)

{% endif %}