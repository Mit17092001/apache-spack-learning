# 🐍 Python for Data Engineering

Python is the most used language in Data Engineering for scripting, data movement, and API interaction.

## Key Concepts to Master:

### 1. Type Hinting
Modern DE projects use type hints for cleaner code and better debugging.
```python
def process_amount(amount: float) -> float:
    return amount * 1.1  # Add 10% tax
```

### 2. List Comprehensions & Lambdas
Efficient ways to transform data on the fly.
```python
prices = [10, 20, 30]
taxed_prices = [p * 1.1 for p in prices]
```

### 3. Handling JSON (API Data)
Most raw data comes in JSON format.
```python
import json
data = '{"id": 1, "name": "Laptop"}'
parsed = json.loads(data)
```

### 4. Pandas (The precursor to Spark)
Pandas is great for small datasets before you move to Spark.

---

## 🛠 Practice Example:
Check `example.py` in this folder to see how to clean a small list of dictionaries.
