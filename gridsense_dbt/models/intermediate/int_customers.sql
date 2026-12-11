SELECT
    customer_id,
    LOWER(TRIM(tariff)) AS tariff,
    LOWER(TRIM(segment)) AS segment,
    LOWER(TRIM(region)) AS region
FROM {{ ref('stg_customers') }}
WHERE customer_id IS NOT NULL