# 🏗 The Star Schema: Sales Example

In Data Engineering, we model data for speed and simplicity in reporting.

## 🌟 The Schema Layout

### 1. The Fact Table (The Center)
**`fact_sales`**
- `sale_id` (Primary Key)
- `date_id` (Foreign Key)
- `product_id` (Foreign Key)
- `customer_id` (Foreign Key)
- `store_id` (Foreign Key)
- `quantity` (Measure)
- `total_price` (Measure)
- `discount_amount` (Measure)

---

### 2. Dimension Tables (The Points of the Star)
**`dim_product`**
- `product_id`
- `name`
- `category`
- `brand`
- `cost_price`

**`dim_customer`**
- `customer_id`
- `full_name`
- `email`
- `city`
- `loyalty_tier`

**`dim_date`**
- `date_id`
- `full_date`
- `day`
- `month`
- `quarter`
- `year`
- `is_weekend`

---

## 🧐 Why use this?
1. **Performance:** Analysts can join `fact_sales` to `dim_product` once to get all info.
2. **Readability:** It's intuitive. To find "Sales by Month," you look at the Fact table and filter by the Date dimension.
3. **Consistency:** One product name exists in one place (`dim_product`).

---

## 🛠 Next Step:
Try to visualize how a "Snowflake Schema" might differ (Hint: It involves normalizing the dimension tables further, e.g., moving 'City' to a `dim_location` table).
