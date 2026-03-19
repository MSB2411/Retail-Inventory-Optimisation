# AWS S3 Setup Guide

## Overview
This guide helps you set up AWS S3 to store and stream retail inventory data for the optimization project.

---

## Step 1: Create AWS S3 Bucket

### Option A: Using AWS Console
1. Go to [AWS S3 Console](https://s3.console.aws.amazon.com/)
2. Click "Create bucket"
3. Enter bucket name: `retail-stream-data-project`
4. Choose region (e.g., `us-east-1`)
5. Keep default settings, click "Create bucket"

### Option B: Using AWS CLI
```bash
aws s3 mb s3://retail-stream-data-project --region us-east-1
```

---

## Step 2: Set Up AWS Credentials

### Option A: Using AWS CLI (Recommended)
```bash
aws configure
```

Then enter:
- **AWS Access Key ID**: [Get from AWS IAM]
- **AWS Secret Access Key**: [Get from AWS IAM]
- **Default region**: us-east-1
- **Default output format**: json

This creates `~/.aws/credentials` file automatically.

### Option B: Manual Credential File
Create `~/.aws/credentials` file:
```ini
[default]
aws_access_key_id = YOUR_ACCESS_KEY
aws_secret_access_key = YOUR_SECRET_KEY
```

Create `~/.aws/config` file:
```ini
[default]
region = us-east-1
output = json
```

### Option C: Environment Variables
```bash
# On Windows (PowerShell)
$env:AWS_ACCESS_KEY_ID = "YOUR_ACCESS_KEY"
$env:AWS_SECRET_ACCESS_KEY = "YOUR_SECRET_KEY"
$env:AWS_DEFAULT_REGION = "us-east-1"

# On macOS/Linux
export AWS_ACCESS_KEY_ID="YOUR_ACCESS_KEY"
export AWS_SECRET_ACCESS_KEY="YOUR_SECRET_KEY"
export AWS_DEFAULT_REGION="us-east-1"
```

---

## Step 3: Prepare Your Data

### Option A: From Local Files
#### 3.1 Generate Local Data First
```bash
cd Retail_Inventory_Optimization
python src/data_generator.py
```

This creates in `data/`:
- `products.csv`
- `sales.csv`
- `inventory.csv`

#### 3.2 Upload to S3
```bash
# Upload all CSV files
aws s3 cp data/products.csv s3://retail-stream-data-project/data/
aws s3 cp data/sales.csv s3://retail-stream-data-project/data/
aws s3 cp data/inventory.csv s3://retail-stream-data-project/data/

# Or upload entire directory
aws s3 sync data/ s3://retail-stream-data-project/data/
```

### Option B: Convert to Parquet First (Recommended for Large Data)
```python
import pandas as pd

# Read CSV files
products = pd.read_csv('data/products.csv')
sales = pd.read_csv('data/sales.csv')
inventory = pd.read_csv('data/inventory.csv')

# Convert to Parquet (more efficient)
products.to_parquet('data/products.parquet', index=False)
sales.to_parquet('data/sales.parquet', index=False)
inventory.to_parquet('data/inventory.parquet', index=False)

# Upload Parquet files
# aws s3 sync data/ s3://retail-stream-data-project/data/
```

---

## Step 4: Verify S3 Upload

```bash
# List S3 bucket contents
aws s3 ls s3://retail-stream-data-project/ --recursive

# Expected output:
# 2024-03-15 10:30:00   12345 data/products.csv
# 2024-03-15 10:30:15   98765 data/sales.csv
# 2024-03-15 10:30:30   54321 data/inventory.csv
```

---

## Step 5: Use AWS Data in Project

### 5.1 Install Dependencies
```bash
pip install -r requirements.txt
```

### 5.2 Load Data from S3 in Python

#### Option A: Using the convenience function
```python
from src.aws_loader import load_retail_data_from_s3

# Load all data at once
products_df, sales_df, inventory_df = load_retail_data_from_s3(
    bucket_name='retail-stream-data-project',
    prefix='data/',
    region='us-east-1'
)
```

#### Option B: Using S3DataLoader class directly
```python
from src.aws_loader import S3DataLoader

# Initialize loader
loader = S3DataLoader(
    bucket_name='retail-stream-data-project',
    region_name='us-east-1'
)

# List files
files = loader.list_files(prefix='data/')
print(f"Files: {files}")

# Load individual files
products = loader.load_file('data/products.csv')
sales = loader.load_file('data/sales.parquet')
inventory = loader.load_file('data/inventory.csv')
```

#### Option C: Load multiple files at once
```python
dataframes = loader.load_multiple_files(prefix='data/', file_type='auto')
for filename, df in dataframes.items():
    print(f"{filename}: {len(df)} rows")
```

### 5.3 Run Optimization with S3 Data
```python
from src.aws_loader import load_retail_data_from_s3
from src.optimization import run_optimization

# Load from S3
products, sales, inventory = load_retail_data_from_s3(
    bucket_name='retail-stream-data-project',
    prefix='data/'
)

# Run optimization
optimizer = run_optimization(products, sales)

# View results
print(optimizer.optimization_results)
```

---

## Step 6: Upload Results Back to S3
```python
from src.aws_loader import S3DataLoader

loader = S3DataLoader('retail-stream-data-project')

# Upload optimization results
loader.upload_csv(optimizer.optimization_results, 'outputs/optimization_results.csv')
loader.upload_parquet(optimizer.optimization_results, 'outputs/optimization_results.parquet')

# Upload visualizations (as images)
# Use boto3 directly for non-CSV/Parquet files:
import boto3
s3 = boto3.client('s3')
s3.upload_file('outputs/demand_analysis.png', 'retail-stream-data-project', 'outputs/demand_analysis.png')
```

---

## Step 7: (Optional) Set Up Real-Time Streaming

### Using Kinesis for Real-Time Data
```python
import boto3
import json
import time

kinesis = boto3.client('kinesis', region_name='us-east-1')

# Stream sales data in real-time
for _, row in sales_df.iterrows():
    record = {
        'product_id': row['product_id'],
        'date': str(row['date']),
        'quantity_sold': int(row['quantity_sold']),
        'price': float(row['price'])
    }
    
    kinesis.put_record(
        StreamName='retail-sales-stream',
        Data=json.dumps(record),
        PartitionKey=row['product_id']
    )
    time.sleep(0.1)  # Throttle to avoid rate limiting
```

---

## Troubleshooting

### Error: "NoCredentialsError: Unable to locate credentials"
**Solution:**
```bash
aws configure  # Set up AWS credentials
```

### Error: "NoSuchBucket: The specified bucket does not exist"
**Solution:**
- Check bucket name spelling
- Verify bucket exists in correct region
- Check IAM permissions

### Error: "AccessDenied: User is not authorized"
**Solution:**
- Verify AWS credentials have S3 permissions
- Check IAM Policy includes `s3:GetObject`, `s3:PutObject`, `s3:ListBucket`

### Slow Performance
**Solution:**
- Use Parquet format instead of CSV (10x faster)
- Partition data by date or product
- Use S3 Select for partial reads

---

## File Structure in S3

Recommended bucket structure:
```
s3://retail-stream-data-project/
├── data/
│   ├── products.csv (or .parquet)
│   ├── sales.csv (or .parquet)
│   └── inventory.csv (or .parquet)
├── outputs/
│   ├── optimization_results.csv
│   ├── recommendations.csv
│   └── visualizations/
│       ├── demand_analysis.png
│       ├── eoq_analysis.png
│       └── ...
└── backups/
    └── historical_results/
```

---

## AWS Cost Optimization

### Storage
- **S3 Standard**: $0.023 per GB/month
- **S3 Intelligent-Tiering**: Auto-archiving for cost savings
- **S3 Glacier**: For backups ($0.004/GB/month)

### Data Transfer
- Free: S3 → EC2 (same region)
- Free: S3 upload from internet
- Charged: S3 → Internet (varies by region)

### Tips
1. Delete old data regularly
2. Use S3 Lifecycle Policies to archive older data
3. Use S3 Select to query without downloading entire files
4. Enable S3 Block Public Access for security

---

## Advanced: Partial Reads with S3 Select

For large files, you can query without downloading everything:

```python
import boto3

s3_client = boto3.client('s3')

# Query CSV with SQL
response = s3_client.select_object_content(
    Bucket='retail-stream-data-project',
    Key='data/sales.csv',
    ExpressionType='SQL',
    Expression='SELECT * FROM s3object WHERE quantity_sold > 100',
    InputSerialization={'CSV': {'FileHeaderInfo': 'USE'}},
    OutputSerialization={'CSV': {}}
)

# Read results
for event in response['Payload']:
    if 'Records' in event:
        print(event['Records']['Payload'].decode('utf-8'))
```

---

## Next Steps
1. ✅ Create S3 bucket
2. ✅ Configure AWS credentials  
3. ✅ Upload data to S3
4. ✅ Test with `aws_loader.py`
5. ✅ Run analysis pipeline with S3 data
6. ✅ Upload results back to S3
7. ✅ (Optional) Set up real-time streaming with Kinesis

**Your project is now cloud-enabled!** 🚀
