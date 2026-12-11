SELECT
    work_order_id,
    asset_id,
    scheduled_date,
    status
FROM {{ source('gridsense', 'maintenance') }}