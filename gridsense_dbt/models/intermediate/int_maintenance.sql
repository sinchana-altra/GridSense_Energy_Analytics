SELECT
    work_order_id,
    asset_id,
    scheduled_date,
    LOWER(TRIM(status)) AS status
FROM {{ ref('stg_maintenance') }}
WHERE work_order_id IS NOT NULL
  AND asset_id IS NOT NULL