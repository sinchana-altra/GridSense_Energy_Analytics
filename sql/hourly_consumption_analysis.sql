SELECT
    DATE(timestamp) AS consumption_date,
    HOUR(timestamp) AS consumption_hour,
    SUM(kwh) AS total_consumption
FROM meters
GROUP BY
    DATE(timestamp),
    HOUR(timestamp)
ORDER BY
    consumption_date,
    consumption_hour;