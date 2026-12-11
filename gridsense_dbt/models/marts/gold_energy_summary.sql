SELECT
    region,
    COUNT(*) AS total_records,
    ROUND(SUM(kwh), 2) AS total_energy_consumption,
    ROUND(AVG(kwh), 2) AS average_energy_consumption,
    ROUND(MAX(kwh), 2) AS peak_recorded_consumption
FROM {{ ref('int_meters') }}
GROUP BY region