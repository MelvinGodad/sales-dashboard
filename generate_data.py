import csv
import random
from datetime import datetime, timedelta

def generate_sales_data(num_rows=1500):
    print("Generating synthetic data...")
    
    # Configuration
    categories = {
        'Electronics': [
            ('Laptop', 45000, 150000), ('Smartphone', 15000, 120000), 
            ('Headphones', 2000, 25000), ('Monitor', 8000, 35000), 
            ('Mouse', 500, 5000), ('Keyboard', 1000, 15000), 
            ('Smart Watch', 3000, 35000), ('Tablet', 12000, 80000)
        ],
        'Clothing': [
            ('T-Shirt', 400, 2500), ('Jeans', 1200, 5000), 
            ('Jacket', 2000, 10000), ('Sneakers', 1500, 12000), 
            ('Hat', 300, 1500), ('Socks', 100, 500), ('Dress', 1500, 8000)
        ],
        'Home & Garden': [
            ('Chair', 2000, 15000), ('Table', 5000, 35000), 
            ('Lamp', 800, 8000), ('Plant Pot', 200, 3000), 
            ('Rug', 1500, 15000), ('Cushion', 300, 2000),
            ('Bookshelf', 3000, 20000)
        ],
        'Books': [
            ('Fiction Novel', 200, 800), ('Science Textbook', 500, 2000), 
            ('Cookbook', 400, 1500), ('Biography', 300, 1200), 
            ('Comic', 150, 600), ('Art Book', 1000, 5000)
        ]
    }
    
    regions = ['North', 'South', 'East', 'West']
    companies = [
        'TechFlow Solutions', 'UrbanGear Retail', 'GreenHome Interiors', 
        'BookWorld Ltd', 'GlobalMart Inc.', 'Alpha Corp', 'BlueSky Traders',
        'NextGen Systems', 'DailyNeeds Store', 'Elite Fashions'
    ]
    
    header = ['Order ID', 'Date', 'Product', 'Category', 'Region', 'Company', 'Quantity', 'Unit Price', 'Total Sales']
    data = []
    start_date = datetime(2023, 1, 1) # Extended to 2 years data
    
    for i in range(num_rows):
        # Date with seasonality (more sales in Q4)
        days_offset = random.randint(0, 730)
        date = start_date + timedelta(days=days_offset)
        month = date.month
        
        # Category and Product
        category_name = random.choice(list(categories.keys()))
        product_info = random.choice(categories[category_name])
        product_name = product_info[0]
        min_price = product_info[1]
        max_price = product_info[2]
        
        # Region and Company
        region = random.choice(regions)
        company = random.choice(companies)
        
        # Price and Quantity
        price = round(random.uniform(min_price, max_price), 2)
        quantity = random.randint(1, 10)
            
        # Seasonality effect on Quantity (higher in Nov/Dec)
        if month in [10, 11, 12]:
            quantity += random.randint(1, 3)
            
        # Seasonality effect on Quantity (higher in Nov/Dec)
        if month in [11, 12]:
            quantity += random.randint(0, 2)
            
        total_sales = round(price * quantity, 2)
        
        data.append([
            f"ORD-{10000+i}",
            date.strftime("%Y-%m-%d"),
            product_name,
            category_name,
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
