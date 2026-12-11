SELECT
    region,
    tariff,
    segment,
    COUNT(DISTINCT customer_id) AS total_customers
FROM {{ ref('int_customers') }}
GROUP BY
    region,
    tariff,
    segment