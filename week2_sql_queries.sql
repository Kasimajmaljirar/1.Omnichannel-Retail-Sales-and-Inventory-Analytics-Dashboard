-- =========================================================================
-- Project 1: Omnichannel Retail Sales and Inventory Analytics Dashboard
-- Week 2: Relational Database Design and SQL Aggregations
-- Database Engine: PostgreSQL / MySQL (Compatible)
-- =========================================================================

-- 1. DATABASE SCHEMA CREATION
-- -------------------------------------------------------------------------
-- Description: Creating the primary table for the cleaned retail sales data.
CREATE TABLE retail_sales (
    order_id VARCHAR(50),
    product VARCHAR(100),
    quantity INT,
    price DECIMAL(10, 2),
    date_time TIMESTAMP,
    store_location VARCHAR(100),
    sales_channel VARCHAR(50),
    total_sales DECIMAL(10, 2),
    day_of_week VARCHAR(15),
    hour_of_day INT,
    month VARCHAR(15),
    year INT
);

-- Note: In a real-world scenario, you would use \copy in PostgreSQL or 
-- LOAD DATA INFILE in MySQL to bulk insert the processed CSV data here.
-- Example (PostgreSQL):
-- \copy retail_sales FROM 'data/processed/retail_sales_cleaned.csv' DELIMITER ',' CSV HEADER;

-- =========================================================================
-- 2. CORE BUSINESS AGGREGATIONS
-- =========================================================================

-- 2.1 Total Revenue Calculation
-- Description: Calculates the macroscopic total revenue generated across all channels.
SELECT 
    SUM(total_sales) AS overarching_total_revenue,
    AVG(total_sales) AS average_revenue_per_order
FROM 
    retail_sales;

-- 2.2 Product Performance: Best-Selling Products by Volume
-- Description: Identifies fast-moving inventory items to prevent stockouts 
-- and minimize dead stock.
SELECT 
    product,
    SUM(quantity) AS total_units_sold,
    SUM(total_sales) AS total_revenue_generated
FROM 
    retail_sales
GROUP BY 
    product
ORDER BY 
    total_units_sold DESC;

-- 2.3 Geographic Sales Distribution
-- Description: Evaluates the financial health of multiple retail nodes 
-- by identifying revenue generation per city location.
SELECT 
    store_location,
    SUM(total_sales) AS regional_revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM 
    retail_sales
GROUP BY 
    store_location
ORDER BY 
    regional_revenue DESC;

-- 2.4 Channel Performance Comparison
-- Description: Unifies physical and digital retail data to track sales 
-- trends between online and offline storefronts.
SELECT 
    sales_channel,
    SUM(total_sales) AS channel_revenue,
    ROUND(AVG(total_sales), 2) AS average_order_value
FROM 
    retail_sales
GROUP BY 
    sales_channel
ORDER BY 
    channel_revenue DESC;

-- 2.5 Time-Series Analysis: Peak Operational Hours
-- Description: Analyzes historical data to predict purchasing spikes 
-- throughout the day for targeted marketing and staffing.
SELECT 
    hour_of_day,
    SUM(total_sales) AS hourly_revenue,
    SUM(quantity) AS units_sold
FROM 
    retail_sales
GROUP BY 
    hour_of_day
ORDER BY 
    hourly_revenue DESC;

-- 2.6 Seasonality and Trend Spotting (Month over Month)
-- Description: Month-over-month (MoM) grouping to forecast inventory 
-- requirements and uncover hidden sales trends.
SELECT 
    year,
    month,
    SUM(total_sales) AS monthly_revenue
FROM 
    retail_sales
GROUP BY 
    year,
    month
ORDER BY 
    year ASC,
    monthly_revenue DESC;

-- 2.7 Weekly Sales Breakdown (Weekday vs. Weekend)
-- Description: Helps Store Managers compare weekday vs weekend sales performance.
SELECT 
    day_of_week,
    SUM(total_sales) AS daily_revenue
FROM 
    retail_sales
GROUP BY 
    day_of_week
ORDER BY 
    daily_revenue DESC;
