SELECT
    meter_id,
    customer_id,
    LOWER(TRIM(region)) AS region,
    timestamp,
    kwh
FROM {{ ref('stg_meters') }}
WHERE meter_id IS NOT NULL
  AND customer_id IS NOT NULL
  AND kwh IS NOT NULL