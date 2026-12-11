SELECT
    location,
    COUNT(*) AS total_weather_records,
    ROUND(AVG(temperature), 2) AS average_temperature,
    ROUND(SUM(rainfall), 2) AS total_rainfall,
    ROUND(AVG(wind), 2) AS average_wind
FROM {{ ref('int_weather') }}
GROUP BY location