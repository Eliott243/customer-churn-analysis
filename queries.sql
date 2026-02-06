-- SQL Analysis for Telco Customer Churn
-- This file contains the queries used to analyze the dataset.

-- 1. Data Validation: Check for duplicates or nulls
SELECT 
    COUNT(*) as total_rows,
    COUNT(DISTINCT customerID) as unique_customers
FROM customers;

-- 2. Overall Churn Rate Calculation
SELECT 
    COUNT(*) as total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as churned_customers,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as FLOAT) / COUNT(*) * 100, 2) as churn_rate_percent
FROM customers;

-- 3. Churn Analysis by Contract Type
-- Logic: Group by Contract and calculate churn rate for each group
SELECT 
    Contract,
    COUNT(*) as total,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as churn_count,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as FLOAT) / COUNT(*) * 100, 2) as churn_rate
FROM customers
GROUP BY Contract
ORDER BY churn_rate DESC;

-- 4. High Value Risk Analysis (MonthlyCharges > 70$)
-- Identifying high-spending customers who have churned
SELECT 
    InternetService,
    PaymentMethod,
    COUNT(*) as total_high_value,
    ROUND(AVG(MonthlyCharges), 2) as avg_charge,
    ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as FLOAT) / COUNT(*) * 100, 2) as churn_rate
FROM customers
WHERE MonthlyCharges > 70
GROUP BY InternetService, PaymentMethod
ORDER BY churn_rate DESC;

-- 5. Customer Lifetime Value (CLV) Proxy
-- Grouping by Tenure Segments
SELECT 
    CASE 
        WHEN tenure <= 6 THEN '0-6 Months'
        WHEN tenure <= 12 THEN '6-12 Months'
        WHEN tenure <= 24 THEN '1-2 Years'
        ELSE '2+ Years'
    END as tenure_segment,
    COUNT(*) as customer_count,
    ROUND(AVG(TotalCharges), 2) as avg_LTV,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as churned
FROM customers
GROUP BY 1
ORDER BY avg_LTV ASC;
