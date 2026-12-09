CREATE DATABASE gridsense_db;
USE gridsense_db;
CREATE TABLE customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    tariff VARCHAR(50),
    segment VARCHAR(50),
    region VARCHAR(50)
);
SHOW TABLES

DESCRIBE meters;
describe substations;
CREATE TABLE outages (
    outage_id VARCHAR(20) PRIMARY KEY,
    asset_id VARCHAR(20),
    start_time DATETIME,
    end_time DATETIME,
    cause VARCHAR(100),
    FOREIGN KEY (asset_id)
        REFERENCES substations(asset_id)
);
SHOW TABLES;
CREATE TABLE weather (
    location VARCHAR(100),
    timestamp DATETIME,
    temperature DECIMAL(6,2),
    rainfall DECIMAL(6,2),
    wind DECIMAL(6,2)
);
show tables;
describe weather;

CREATE TABLE maintenance (
    work_order_id VARCHAR(20) PRIMARY KEY,
    asset_id VARCHAR(20),
    scheduled_date DATE,
    status VARCHAR(50),
    FOREIGN KEY (asset_id)
        REFERENCES substations(asset_id)
);
describe maintenance;
show tables;

SELECT * FROM customers;
SELECT * FROM meters;
SELECT COUNT(*) AS total_meters
FROM meters;

SELECT COUNT(*) AS total_substations
FROM substations;

INSERT INTO substations (
    asset id,
    region,
    capacity,
    status
)
SELECT
    asset_id,
    region,
    capacity,
    status,
FROM substations_staging;

DESCRIBE substations_staging;

SELECT * FROM substations_staging LIMIT 5;

SELECT
    SUM(kwh) AS total_energy_consumption
FROM meters;

SELECT
    AVG(kwh) AS average_energy_consumption
FROM meters;

SELECT
    region,
    SUM(kwh) AS total_consumption
FROM meters
GROUP BY region
ORDER BY total_consumption DESC;

SELECT
    c.customer_id,
    c.region,
    c.tariff,
    c.segment,
    SUM(m.kwh) AS total_consumption
FROM customers c
JOIN meters m
    ON c.customer_id = m.customer_id
GROUP BY
    c.customer_id,
    c.region,
    c.tariff,
    c.segment
ORDER BY total_consumption DESC;

SELECT
    customer_id,
    SUM(kwh) AS total_consumption
FROM meters
GROUP BY customer_id
ORDER BY total_consumption DESC
LIMIT 3;

SELECT
    c.tariff,
    SUM(m.kwh) AS total_consumption,
    AVG(m.kwh) AS average_consumption,
    COUNT(DISTINCT c.customer_id) AS total_customers
FROM customers c
JOIN meters m
    ON c.customer_id = m.customer_id
GROUP BY c.tariff
ORDER BY total_consumption DESC;




