import csv
import random
from datetime import datetime, timedelta

def generate_sales_data(num_rows=1500):
    print("Generating synthetic data...")
    
    # Configuration
    categories = {
        'Electronics': ['Laptop', 'Smartphone', 'Headphones', 'Monitor', 'Mouse'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Sneakers', 'Hat'],
        'Home & Garden': ['Chair', 'Table', 'Lamp', 'Plant Pot', 'Rug'],
        'Books': ['Fiction Novel', 'Science Textbook', 'Cookbook', 'Biography', 'Comic']
    }
    
    regions = ['North', 'South', 'East', 'West']
    companies = ['TechFlow', 'UrbanGear', 'GreenHome', 'BookWorld', 'GlobalMart']
    
    header = ['Order ID', 'Date', 'Product', 'Category', 'Region', 'Company', 'Quantity', 'Unit Price', 'Total Sales']
    data = []
    start_date = datetime(2024, 1, 1)
    
    for i in range(num_rows):
        # Date with seasonality (more sales in Q4)
        days_offset = random.randint(0, 365)
        date = start_date + timedelta(days=days_offset)
        month = date.month
        
        # Category and Product
        category = random.choice(list(categories.keys()))
        product = random.choice(categories[category])
        
        # Region and Company
        region = random.choice(regions)
        company = random.choice(companies)
        
        # Price and Quantity (INR)
        if category == 'Electronics':
            price = round(random.uniform(5000, 150000), 2) # Laptops, phones etc.
            quantity = random.randint(1, 3)
        elif category == 'Clothing':
            price = round(random.uniform(500, 5000), 2)
            quantity = random.randint(1, 5)
        elif category == 'Home & Garden':
            price = round(random.uniform(1000, 20000), 2)
            quantity = random.randint(1, 4)
        else: # Books
            price = round(random.uniform(200, 2000), 2)
            quantity = random.randint(1, 6)
            
        # Seasonality effect on Quantity (higher in Nov/Dec)
        if month in [11, 12]:
            quantity += random.randint(0, 2)
            
        total_sales = round(price * quantity, 2)
        
        data.append([
            f"ORD-{10000+i}",
            date.strftime("%Y-%m-%d"),
            product,
            category,
            region,
            company,
            quantity,
            price,
            total_sales
        ])
        
    # Save to CSV
    output_file = 'sales_data.csv'
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)
        
    print(f"Successfully generated {num_rows} rows of data to {output_file}")

if __name__ == "__main__":
    generate_sales_data()
