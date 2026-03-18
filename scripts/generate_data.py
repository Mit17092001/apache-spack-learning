import csv
import random
from datetime import datetime, timedelta

def generate_sample_data(filename, num_rows=1000):
    products = ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Monitor']
    cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['transaction_id', 'date', 'product', 'amount', 'city'])
        
        for i in range(num_rows):
            date = datetime.now() - timedelta(days=random.randint(0, 30))
            writer.writerow([
                f'TXN_{i:04d}',
                date.strftime('%Y-%m-%d'),
                random.choice(products),
                round(random.uniform(50, 1500), 2),
                random.choice(cities)
            ])
    print(f"Generated {num_rows} rows of raw data in {filename}")

if __name__ == "__main__":
    generate_sample_data('data/raw_sales.csv')
