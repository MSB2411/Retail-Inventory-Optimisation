## Streaming Data Pipeline Setup

Your project now supports **real-time streaming** with daily data updates!

---

## How It Works

### Architecture
```
Daily CSV Uploads → S3 Bucket → Streaming Pipeline → Optimization → S3 Results
```

1. **CSV uploads** arrive in `data/` folder daily
2. **Pipeline** monitors S3 for new files
3. **Optimization** runs on incoming data
4. **Results** saved to `outputs/` with timestamp

---

## Quick Start

### Step 1: Upload Initial Sample Data

```powershell
python setup_streaming_data.py
```

This will:
- Generate 50 products, 365 days of data
- Save to local `data/` folder
- Upload to S3 bucket

### Step 2: Run Streaming Pipeline

```powershell
python streaming_pipeline.py
```

This will:
- Check S3 for data files
- Load products.csv, sales.csv, inventory.csv
- Run optimization
- Save results with timestamp to `outputs/`

### Expected Output

```
======================================================================
RETAIL INVENTORY OPTIMIZATION - STREAMING PIPELINE
======================================================================

Checking for new data files...
✓ Found 3 file(s):
  • data/sales.csv (18250 bytes)
  • data/products.csv (1234 bytes)
  • data/inventory.csv (45678 bytes)

======================================================================
STREAMING DATA INGESTION
======================================================================

Timestamp: 2026-03-18 10:30:45
✓ Loaded CSV: data/products.csv (50 rows)
✓ Loaded CSV: data/sales.csv (18250 rows)

======================================================================
RUNNING OPTIMIZATION ON STREAMING DATA
======================================================================

Records: 18250 sales transactions
✓ EOQ calculation complete
✓ Reorder Point calculation complete
✓ Inventory level optimization complete

======================================================================
SAVING RESULTS TO S3
======================================================================

✓ Saved optimization results
✓ Saved EOQ results
✓ Saved ROP results
✓ Saved recommendations
✓ Saved metadata

======================================================================
OPTIMIZATION SUMMARY
======================================================================

Total Annual Cost: $45,678.90
Products Analyzed: 50
Results saved to: s3://retail-inventory-optimization-data/outputs/
```

---

## Daily Workflow

### Option 1: Manual Run

Each day when you upload new data:

```powershell
python streaming_pipeline.py
```

### Option 2: Automated (Windows Task Scheduler)

Create a daily scheduled task to run automatically:

```powershell
# Create task (run as admin)
$trigger = New-ScheduledTaskTrigger -Daily -At 02:00AM
$action = New-ScheduledTaskAction -Execute "python" -Argument "C:\path\to\streaming_pipeline.py"
Register-ScheduledTask -TaskName "RetailInventoryStreaming" -Trigger $trigger -Action $action
```

### Option 3: AWS Lambda (Advanced)

Set up AWS Lambda to trigger automatically when new files are uploaded:
- Lambda function: Runs `streaming_pipeline.py` 
- Trigger: S3 event (new file in `data/` folder)
- Schedule: Every time you upload

---

## Uploading New Data

### Via AWS Console

1. Go to **S3 Console**
2. Open bucket: `retail-inventory-optimization-data`
3. Navigate to `data/` folder
4. Click **Upload**
5. Select your CSV file
6. Click **Upload**

### Via Command Line

```powershell
# Upload single file
aws s3 cp your_sales_data.csv s3://retail-inventory-optimization-data/data/

# Upload with timestamp
$date = Get-Date -Format "yyyyMMdd"
aws s3 cp sales.csv s3://retail-inventory-optimization-data/data/sales_$date.csv
```

### Via boto3 Python

```python
from src.aws_loader import S3DataLoader
import pandas as pd

loader = S3DataLoader('retail-inventory-optimization-data')

# Load your data
df = pd.read_csv('new_sales_data.csv')

# Upload to S3
loader.upload_csv(df, 'data/sales_new.csv')
```

---

## File Structure

```
S3://retail-inventory-optimization-data/
├── data/
│   ├── products.csv              # Product master (updates rarely)
│   ├── sales.csv                 # Sales data (updates daily)
│   ├── sales_20260318.csv        # Timestamped versions
│   └── inventory.csv             # Inventory (updates daily)
│
├── outputs/
│   ├── optimization_results.csv          # Latest results
│   ├── optimization_results_20260318_102045.csv  # Timestamped
│   ├── eoq_results_20260318_102045.csv
│   ├── rop_results_20260318_102045.csv
│   ├── recommendations_20260318_102045.csv
│   └── metadata_20260318_102045.json     # Processing metadata
└── backups/
    └── (Optional) Historical versions
```

---

## Key Features

### Timestamped Results
Every run creates timestamped files:
- `optimization_results_20260318_102045.csv` (YYYYMMDD_HHMMSS)
- Never overwrites previous results
- Easy to track updates

### Metadata Tracking
Each run saves metadata:
```json
{
  "timestamp": "20260318_102045",
  "processed_at": "2026-03-18T10:20:45.123456",
  "total_cost": 45678.90,
  "products_analyzed": 50,
  "files_saved": [...]
}
```

### Automatic Processing
- **Detects** new CSV files in `data/` folder
- **Loads** products, sales, inventory
- **Optimizes** inventory levels
- **Saves** results with timestamp
- **Tracks** all changes

---

## Monitoring & Troubleshooting

### Check Latest Results

```python
from streaming_pipeline import StreamingDataPipeline

pipeline = StreamingDataPipeline('retail-inventory-optimization-data')
latest_results = pipeline.get_latest_results()
print(latest_results.head())
```

### View Processing History

```powershell
# List all results by date
aws s3 ls s3://retail-inventory-optimization-data/outputs/ --recursive
```

### Common Issues

**Issue:** Pipeline says "No data files found"
**Solution:** Check files are in `data/` folder, not root

**Issue:** Permission denied uploading to S3
**Solution:** Check AWS credentials have S3FullAccess policy

**Issue:** Slow processing
**Solution:** Use Parquet format instead of CSV for large files

---

## Next Steps

1. ✅ Run `setup_streaming_data.py` to upload initial data
2. ✅ Run `streaming_pipeline.py` to process
3. ✅ Check `outputs/` folder for results
4. ✅ Upload new CSV files daily
5. ✅ Re-run pipeline to update optimization
6. (Optional) Set up automated scheduling
7. (Optional) Connect to Tableau/Power BI for dashboards

---

**Your streaming pipeline is ready!** 🚀

For questions or advanced setup, check `AWS_SETUP.md`
