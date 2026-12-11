SELECT
    location,
    timestamp,
    temperature,
    rainfall,
    wind
FROM {{ source('gridsense', 'weather') }}