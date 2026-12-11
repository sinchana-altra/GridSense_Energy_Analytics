SELECT
    cause,
    COUNT(*) AS total_outages,
    ROUND(
        AVG(TIMESTAMPDIFF(MINUTE, start_time, end_time)) / 60,
        2
    ) AS average_outage_duration_hours
FROM {{ ref('int_outages') }}
WHERE end_time IS NOT NULL
  AND end_time >= start_time
GROUP BY cause