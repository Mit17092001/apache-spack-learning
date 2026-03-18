# 📊 SQL for Data Engineering

SQL is the language of the Data Warehouse. Every pipeline usually ends with SQL.

## Advanced SQL Concepts:

### 1. Common Table Expressions (CTEs)
Makes complex queries readable by breaking them into parts.
```sql
WITH regional_sales AS (
    SELECT region, SUM(amount) as total
    FROM sales
    GROUP BY region
)
SELECT * FROM regional_sales WHERE total > 10000;
```

### 2. Window Functions
Perform calculations across a set of table rows that are related to the current row.
- `RANK()`: Rank rows within a partition.
- `LEAD()`/`LAG()`: Compare current row with previous/next row.
```sql
SELECT 
    date, 
    amount, 
    LAG(amount) OVER (ORDER BY date) as prev_day_sales
FROM daily_sales;
```

### 3. Joins
- **Inner Join:** Match in both tables.
- **Left Join:** Everything from Left, matches from Right (Very common for enrichment).

---

## 🛠 Practice Example:
Check `practice_queries.sql` for real-world scenarios.
