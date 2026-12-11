SELECT
    meter_id,
    customer_id,
    region,
    timestamp,
    kwh
FROM {{ source('gridsense', 'meters') }}