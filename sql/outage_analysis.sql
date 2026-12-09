SELECT
    outage_id,
    asset_id,
    cause,
    start_time,
    end_time,
    TIMESTAMPDIFF(
        MINUTE,
        start_time,
        end_time
    ) AS outage_duration_minutes
FROM outages
ORDER BY outage_duration_minutes DESC;