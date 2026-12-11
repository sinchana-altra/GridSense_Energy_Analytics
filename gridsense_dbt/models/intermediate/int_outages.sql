SELECT
    outage_id,
    asset_id,
    start_time,
    end_time,
    LOWER(TRIM(cause)) AS cause
FROM {{ ref('stg_outages') }}
WHERE outage_id IS NOT NULL
  AND asset_id IS NOT NULL