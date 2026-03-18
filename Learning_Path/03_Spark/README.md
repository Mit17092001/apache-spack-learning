# 🔥 Apache Spark (Big Data Processing)

Spark is a distributed processing engine. It splits data into "partitions" and processes them across multiple computers (nodes) simultaneously.

## Core Concepts:

### 1. DataFrames
Think of a Spark DataFrame as a table spread across a cluster. It's structured like SQL but can be manipulated with Python (PySpark).

### 2. Lazy Evaluation
Spark doesn't run your code immediately. It builds a plan (DAG) and only executes when you call an "Action" (like `.show()`, `.collect()`, or `.write()`).

### 3. Basic Transformations
- `.filter()`: Remove unwanted rows.
- `.withColumn()`: Create or modify columns.
- `.groupBy()`: Aggregate data.

### 4. Partitions
The size and number of partitions determine how fast Spark runs. Too many = overhead; too few = running out of memory.

---

## 🛠 Practice Example:
Check `spark_lab.py` to see a simplified version of the main project's logic.
