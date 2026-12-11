SELECT
    asset_id,
    LOWER(TRIM(region)) AS region,
    capacity,
    LOWER(TRIM(status)) AS status
FROM {{ ref('stg_substations') }}
WHERE asset_id IS NOT NULL