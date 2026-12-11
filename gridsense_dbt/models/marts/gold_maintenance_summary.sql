SELECT
    status,
    COUNT(*) AS total_work_orders
FROM {{ ref('int_maintenance') }}
GROUP BY status