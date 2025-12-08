import csv
from collections import defaultdict
from datetime import datetime

def analyze_sales():
    print("Analyzing sales data...")
    
    sales_by_product = defaultdict(float)
    sales_by_category = defaultdict(float)
    sales_by_region = defaultdict(float)
    sales_by_company = defaultdict(float)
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
                company = row['Company']
                
                # Aggregations
                total_revenue += amount
                total_orders += 1
                sales_by_product[product] += amount
                sales_by_category[category] += amount
                sales_by_region[region] += amount
                sales_by_company[company] += amount
                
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
## Top Customers
"""
    for comp, sales in sorted(sales_by_company.items(), key=lambda x: x[1], reverse=True)[:5]:
        report += f"- {comp}: ${sales:,.2f}\n"
        
    report += f"""
## Seasonality
- **Peak Sales Month**: {peak_month[0]} (${peak_month[1]:,.2f})
"""

    with open('insights_report.md', 'w', encoding='utf-8') as f:
        f.write(report)
        
    print("Analysis complete. Report saved to insights_report.md")
    print(report)
    
    # Generate Visualizations
    generate_charts(sales_by_month, sales_by_category, sales_by_product, sales_by_region)

def generate_charts(sales_by_month, sales_by_category, sales_by_product, sales_by_region):
    print("Generating charts...")
    import matplotlib.pyplot as plt
    
    # Set style
    plt.style.use('ggplot')
    
    # 1. Monthly Trend
    plt.figure(figsize=(12, 6))
    sorted_months = sorted(sales_by_month.keys())
    values = [sales_by_month[m] for m in sorted_months]
    plt.plot(sorted_months, values, marker='o', color='#3366ff', linewidth=2)
    plt.title('Monthly Sales Trend', fontsize=14)
    plt.xlabel('Month')
    plt.ylabel('Revenue')
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('viz_trend.png')
    plt.close()
    
    # 2. Category Performance
    plt.figure(figsize=(10, 6))
    categories = list(sales_by_category.keys())
    values = list(sales_by_category.values())
    plt.bar(categories, values, color=['#3366ff', '#3EBD93', '#F4A261', '#E76F51'])
    plt.title('Sales by Category', fontsize=14)
    plt.ylabel('Revenue')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('viz_category.png')
    plt.close()
    
    # 3. Top Products
    plt.figure(figsize=(10, 6))
    top_products = sorted(sales_by_product.items(), key=lambda x: x[1], reverse=True)[:5]
    products = [p[0] for p in top_products]
    values = [p[1] for p in top_products]
    plt.barh(products, values, color='#3366ff')
    plt.title('Top 5 Products', fontsize=14)
    plt.xlabel('Revenue')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('viz_products.png')
    plt.close()
    
    # 4. Sales by Region
    plt.figure(figsize=(8, 8))
    regions = list(sales_by_region.keys())
    values = list(sales_by_region.values())
    plt.pie(values, labels=regions, autopct='%1.1f%%', startangle=90, colors=['#3366ff', '#3EBD93', '#F4A261', '#E76F51'])
    plt.title('Sales by Region', fontsize=14)
    plt.axis('equal') # Equal aspect ratio ensures that pie is drawn as a circle.
    plt.tight_layout()
    plt.savefig('viz_region.png')
    plt.close()
    
    print("Charts saved: viz_trend.png, viz_category.png, viz_products.png, viz_region.png")

if __name__ == "__main__":
    analyze_sales()
