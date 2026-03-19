"""
Retail Inventory Data Generator
Generates synthetic retail data for inventory optimization analysis
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_product_data(num_products=50):
    """
    Generate product master data
    """
    np.random.seed(42)
    
    categories = ['Electronics', 'Clothing', 'Food & Beverages', 'Home & Garden', 'Sports']
    
    products = {
        'product_id': [f'P{str(i).zfill(4)}' for i in range(1, num_products + 1)],
        'product_name': [f'Product_{i}' for i in range(1, num_products + 1)],
        'category': np.random.choice(categories, num_products),
        'unit_cost': np.random.uniform(10, 500, num_products).round(2),
        'holding_cost_per_unit': np.random.uniform(0.5, 10, num_products).round(2),
        'order_cost': np.random.uniform(25, 200, num_products).round(2),
        'lead_time_days': np.random.randint(1, 15, num_products),
        'reorder_point': np.random.randint(50, 500, num_products),
        'safety_stock': np.random.randint(20, 200, num_products),
    }
    
    return pd.DataFrame(products)

def generate_sales_data(num_products=50, num_days=365):
    """
    Generate historical sales data
    """
    np.random.seed(42)
    
    start_date = datetime(2023, 1, 1)
    
    data = []
    for product_id in range(1, num_products + 1):
        daily_demand = np.random.poisson(50) if product_id % 2 == 0 else np.random.poisson(30)
        for day in range(num_days):
            date = start_date + timedelta(days=day)
            demand = max(0, daily_demand + np.random.normal(0, 10))
            data.append({
                'product_id': f'P{str(product_id).zfill(4)}',
                'date': date,
                'quantity_sold': int(demand),
                'price': np.random.uniform(20, 600)
            })
    
    return pd.DataFrame(data)

def generate_inventory_data(num_products=50, num_days=365):
    """
    Generate inventory transaction data
    """
    np.random.seed(42)
    
    start_date = datetime(2023, 1, 1)
    
    data = []
    for product_id in range(1, num_products + 1):
        current_stock = np.random.randint(100, 1000)
        for day in range(num_days):
            date = start_date + timedelta(days=day)
            # Random movements
            inbound = np.random.binomial(1, 0.3) * np.random.randint(0, 500)
            outbound = np.random.randint(0, 100)
            current_stock = max(0, current_stock + inbound - outbound)
            
            data.append({
                'product_id': f'P{str(product_id).zfill(4)}',
                'date': date,
                'opening_stock': current_stock,
                'inbound_qty': inbound,
                'outbound_qty': outbound,
                'closing_stock': current_stock,
                'warehouse_id': f'W{str(np.random.randint(1, 4)).zfill(2)}'
            })
    
    return pd.DataFrame(data)

def save_data(data_dir='data'):
    """
    Save all generated data to CSV files
    """
    os.makedirs(data_dir, exist_ok=True)
    
    print("Generating retail inventory data...")
    
    # Generate and save data
    products_df = generate_product_data(50)
    products_df.to_csv(os.path.join(data_dir, 'products.csv'), index=False)
    print(f"✓ Products data saved ({len(products_df)} products)")
    
    sales_df = generate_sales_data(50, 365)
    sales_df.to_csv(os.path.join(data_dir, 'sales.csv'), index=False)
    print(f"✓ Sales data saved ({len(sales_df)} transactions)")
    
    inventory_df = generate_inventory_data(50, 365)
    inventory_df.to_csv(os.path.join(data_dir, 'inventory.csv'), index=False)
    print(f"✓ Inventory data saved ({len(inventory_df)} records)")
    
    print("\nData generation complete!")
    return products_df, sales_df, inventory_df

if __name__ == '__main__':
    save_data()
