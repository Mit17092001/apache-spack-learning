# 🔄 Apache Airflow (Orchestration)

Airflow is like a "Manager" for your scripts. It ensures Task B only starts after Task A succeeds.

## Key Pillars:

### 1. The DAG (Directed Acyclic Graph)
A collection of all the tasks you want to run, organized in a way that reflects their relationships and dependencies.

### 2. Operators
These define what actually gets done:
- `PythonOperator`: Runs a Python function.
- `BashOperator`: Runs a terminal command.
- `SparkSubmitOperator`: Triggers a Spark job.

### 3. Scheduling
You can set pipelines to run `@daily`, `@hourly`, or using Cron logic (e.g., `0 0 * * *`).

### 4. Idempotency (Crucial Concept)
A pipeline is "Idempotent" if running it multiple times with the same input produces the same result without duplicating data.

---

## 🛠 Practice Example:
Check `dag_structure.py` to see how dependencies are linked.
