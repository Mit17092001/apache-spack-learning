-- ### SQL Practice for Data Engineers ###

-- 1. Common Table Expressions (CTEs)
-- Objective: Find the top 3 selling products in each city.

WITH CityProductSales AS (
    SELECT 
        city, 
        product, 
        SUM(amount) as total_revenue,
        RANK() OVER (PARTITION BY city ORDER BY SUM(amount) DESC) as sales_rank
    FROM sales_table
    GROUP BY city, product
)
SELECT * 
FROM CityProductSales 
WHERE sales_rank <= 3;


-- 2. Window Functions (Lag/Lead)
-- Objective: Compare today's sales with yesterday's to calculate growth.

SELECT 
    sale_date,
    total_amount,
    LAG(total_amount) OVER (ORDER BY sale_date) as previous_day_amount,
    (total_amount - LAG(total_amount) OVER (ORDER BY sale_date)) / LAG(total_amount) OVER (ORDER BY sale_date) * 100 as growth_percentage
FROM daily_revenue;


-- 3. Handling Nulls and Coalesce
-- Objective: Replace missing category with 'Unknown'.

SELECT 
    product_name,
    COALESCE(category, 'Unknown') as product_category,
    amount
FROM raw_data;


-- 4. Left Join for Enrichment
-- Objective: Link transactions to product meta-data.

SELECT 
    t.transaction_id,
    t.amount,
    p.category,
    p.supplier_name
FROM transactions t
LEFT JOIN product_metadata p ON t.product_id = p.id;
