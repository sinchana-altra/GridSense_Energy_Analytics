SELECT
    outage_id,
    asset_id,
    start_time,
    end_time,
    cause
FROM {{ source('gridsense', 'outages') }}