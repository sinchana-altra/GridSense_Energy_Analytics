SELECT
    customer_id,
    tariff,
    segment,
    region
FROM {{ source('gridsense', 'customers') }}