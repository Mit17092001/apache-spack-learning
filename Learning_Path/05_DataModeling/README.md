# 🏗 Data Modeling & Warehousing

This is about *how* you store data so it's easy for analysts to use.

## The Star Schema
The most popular modeling technique in Data Warehousing.

### 1. Fact Tables
Store the quantitative data (e.g., `sales`, `clicks`, `sensor_readings`).
- Contains IDs and Numbers.
- Very large (millions/billions of rows).

### 2. Dimension Tables
Store the descriptive data (e.g., `products`, `customers`, `stores`).
- Contains text and categories.
- Smaller and slower to change.

## OLTP vs OLAP
- **OLTP (Online Transaction Processing):** Databases designed for fast writes (e.g., PostgreSQL for a website).
- **OLAP (Online Analytical Processing):** Databases designed for fast reads/aggregations (e.g., Snowflake, BigQuery).

---

## 🛠 Design Tip:
Always aim for **One Version of the Truth**. Avoid duplicating logic across different pipelines.
