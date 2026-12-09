SELECT
    status,
    COUNT(*) AS total_work_orders
FROM maintenance
GROUP BY status
ORDER BY total_work_orders DESC;

SELECT
    asset_id,
    COUNT(*) AS total_maintenance
FROM maintenance
GROUP BY asset_id
ORDER BY total_maintenance DESC;