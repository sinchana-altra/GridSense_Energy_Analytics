SELECT
    LOWER(TRIM(location)) AS location,
    timestamp,
    temperature,
    rainfall,
    wind
FROM {{ ref('stg_weather') }}
WHERE location IS NOT NULL