SELECT
    asset_id,
    region,
    capacity,
    status
FROM {{ source('gridsense', 'substations') }}