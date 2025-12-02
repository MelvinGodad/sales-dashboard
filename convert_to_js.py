import csv
import json

def convert_csv_to_js():
    data = []
    try:
        with open('sales_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Convert numeric types
                row['Quantity'] = int(row['Quantity'])
                row['Unit Price'] = float(row['Unit Price'])
                row['Total Sales'] = float(row['Total Sales'])
                # Company is string, no conversion needed
                data.append(row)
    except FileNotFoundError:
        print("Error: sales_data.csv not found.")
        return

    js_content = f"const salesData = {json.dumps(data, indent=2)};"
    
    with open('data.js', 'w', encoding='utf-8') as f:
        f.write(js_content)
    
    print(f"Successfully converted {len(data)} rows to data.js")

if __name__ == "__main__":
    convert_csv_to_js()
