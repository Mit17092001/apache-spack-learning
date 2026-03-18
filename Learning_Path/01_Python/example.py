# Example: Basic Data Cleaning with Python

data = [
    {"id": 1, "product": "laptop", "price": 1200},
    {"id": 2, "product": "smartphone", "price": 800},
    {"id": 3, "product": "tablet", "price": None}, # Missing value
    {"id": 4, "product": "HEADPHONES", "price": 150}
]

def clean_data(raw_data):
    cleaned = []
    for item in raw_data:
        # 1. Handle missing values
        if item['price'] is None:
            continue
        
        # 2. Standardize text
        item['product'] = item['product'].lower()
        
        # 3. Apply transformation (Tax)
        item['price_with_tax'] = round(item['price'] * 1.1, 2)
        
        cleaned.append(item)
    return cleaned

if __name__ == "__main__":
    result = clean_data(data)
    for row in result:
        print(row)
