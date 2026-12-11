SELECT
    region,
    status,
    COUNT(*) AS total_substations,
    ROUND(SUM(capacity), 2) AS total_capacity
FROM {{ ref('int_substations') }}
GROUP BY
    region,
    status