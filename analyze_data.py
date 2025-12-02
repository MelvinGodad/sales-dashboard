import csv
from collections import defaultdict
from datetime import datetime

def analyze_sales():
    print("Analyzing sales data...")
    
    sales_by_product = defaultdict(float)
    sales_by_category = defaultdict(float)
    sales_by_region = defaultdict(float)
    sales_by_month = defaultdict(float)
    total_revenue = 0
    total_orders = 0
    
    with open('sales_data.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                amount = float(row['Total Sales'])
                date_str = row['Date']
                product = row['Product']
                category = row['Category']
                region = row['Region']
                
                # Aggregations
                total_revenue += amount
                total_orders += 1
                sales_by_product[product] += amount
                sales_by_category[category] += amount
                sales_by_region[region] += amount
                
                # Monthly Trend
                dt = datetime.strptime(date_str, '%Y-%m-%d')
                month_key = dt.strftime('%Y-%m')
                sales_by_month[month_key] += amount
                
            except ValueError:
                continue
                
    # Top Products
    top_products = sorted(sales_by_product.items(), key=lambda x: x[1], reverse=True)[:5]
    
    # Peak Month
    peak_month = max(sales_by_month.items(), key=lambda x: x[1])
    
    # Output Report
    report = f"""
# Executive Sales Summary

## Key Performance Indicators
- **Total Revenue**: ${total_revenue:,.2f}
- **Total Orders**: {total_orders:,}
- **Average Order Value**: ${total_revenue/total_orders:,.2f}

## Top Performing Products
"""
    for prod, sales in top_products:
        report += f"- {prod}: ${sales:,.2f}\n"
        
    report += f"""
## Sales by Category
"""
    for cat, sales in sorted(sales_by_category.items(), key=lambda x: x[1], reverse=True):
        report += f"- {cat}: ${sales:,.2f}\n"

    report += f"""
## Regional Performance
"""
    for reg, sales in sorted(sales_by_region.items(), key=lambda x: x[1], reverse=True):
        report += f"- {reg}: ${sales:,.2f}\n"
        
    report += f"""
## Seasonality
- **Peak Sales Month**: {peak_month[0]} (${peak_month[1]:,.2f})
"""

    with open('insights_report.md', 'w', encoding='utf-8') as f:
        f.write(report)
        
    print("Analysis complete. Report saved to insights_report.md")
    print(report)

if __name__ == "__main__":
    analyze_sales()
