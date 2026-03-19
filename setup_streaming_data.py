"""
Upload sample data to S3 to start the streaming pipeline
"""

import sys
sys.path.insert(0, 'src')

from data_generator import generate_product_data, generate_sales_data, generate_inventory_data
from aws_loader import S3DataLoader
import os

BUCKET_NAME = 'retail-inventory-optimization-data'
REGION = 'us-east-1'

print("="*70)
print("SETUP: Generate Sample Data and Upload to S3")
print("="*70)

# Step 1: Generate data
print("\n[1/3] Generating sample retail data...")
products_df = generate_product_data(50)
sales_df = generate_sales_data(50, 365)
inventory_df = generate_inventory_data(50, 365)
print("✓ Generated 50 products, 365 days of sales/inventory data")

# Step 2: Save locally
print("\n[2/3] Saving locally to data/ folder...")
os.makedirs('data', exist_ok=True)
products_df.to_csv('data/products.csv', index=False)
sales_df.to_csv('data/sales.csv', index=False)
inventory_df.to_csv('data/inventory.csv', index=False)
print("✓ Saved to: data/products.csv, data/sales.csv, data/inventory.csv")

# Step 3: Upload to S3
print("\n[3/3] Uploading to S3 bucket...")
loader = S3DataLoader(bucket_name=BUCKET_NAME, region_name=REGION)

loader.upload_csv(products_df, 'data/products.csv')
loader.upload_csv(sales_df, 'data/sales.csv')
loader.upload_csv(inventory_df, 'data/inventory.csv')

print("\n" + "="*70)
print("✓ SUCCESS!")
print("="*70)
print(f"\nSample data uploaded to S3://{BUCKET_NAME}/data/")
print("\nNext steps:")
print("  1. Run: python streaming_pipeline.py")
print("  2. This will process data and save optimization results")
print("  3. Upload new CSV files to 'data/' folder for continuous updates")
print("\nFor new CSV uploads:")
print("  - Add new sales.csv to: data/sales_YYYYMMDD.csv")
print("  - Pipeline will automatically process and update results")
