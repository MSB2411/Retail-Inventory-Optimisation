"""
Streaming Data Pipeline for Retail Inventory Optimization
Monitors S3 for new CSV files and processes them in real-time
"""

import boto3
import pandas as pd
from datetime import datetime
import json
import sys
sys.path.insert(0, '.')

from src.optimization import run_optimization
from src.aws_loader import S3DataLoader

class StreamingDataPipeline:
    """
    Real-time data processing pipeline
    - Monitors S3 for new data files
    - Processes incoming data
    - Updates optimization results
    """
    
    def __init__(self, bucket_name, region='us-east-1'):
        self.bucket_name = bucket_name
        self.region = region
        self.s3_loader = S3DataLoader(bucket_name=bucket_name, region_name=region)
        self.s3_client = boto3.client('s3', region_name=region)
        
    def list_new_files(self, prefix='data/', since_date=None):
        """
        List new files uploaded since a certain date
        
        Args:
            prefix: S3 path prefix
            since_date: datetime object to filter files (optional)
        
        Returns:
            List of file keys
        """
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix
            )
            
            if 'Contents' not in response:
                return []
            
            files = []
            for obj in response['Contents']:
                if not obj['Key'].endswith('/'):  # Skip folders
                    if since_date is None or obj['LastModified'].replace(tzinfo=None) > since_date:
                        files.append({
                            'Key': obj['Key'],
                            'LastModified': obj['LastModified'],
                            'Size': obj['Size']
                        })
            
            return sorted(files, key=lambda x: x['LastModified'], reverse=True)
            
        except Exception as e:
            print(f"Error listing files: {e}")
            return []
    
    def load_streaming_data(self, sales_file, products_file=None, inventory_file=None):
        """
        Load streaming data from S3
        
        Args:
            sales_file: Path to sales CSV in S3
            products_file: Path to products CSV (optional)
            inventory_file: Path to inventory CSV (optional)
        
        Returns:
            DataFrames: (products_df, sales_df, inventory_df)
        """
        print(f"\n{'='*70}")
        print("STREAMING DATA INGESTION")
        print(f"{'='*70}")
        print(f"\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        sales_df = self.s3_loader.load_file(sales_file)
        
        products_df = None
        if products_file:
            products_df = self.s3_loader.load_file(products_file)
        
        inventory_df = None
        if inventory_file:
            inventory_df = self.s3_loader.load_file(inventory_file)
        
        return products_df, sales_df, inventory_df
    
    def process_streaming_data(self, products_df, sales_df):
        """
        Run optimization on streaming data
        
        Args:
            products_df: Products dataframe
            sales_df: Sales dataframe (new data)
        
        Returns:
            Optimization results
        """
        print(f"\n{'='*70}")
        print("RUNNING OPTIMIZATION ON STREAMING DATA")
        print(f"{'='*70}")
        print(f"Records: {len(sales_df)} sales transactions")
        print(f"Products: {len(products_df) if products_df is not None else 'N/A'}")
        
        # Run optimization
        optimizer = run_optimization(products_df, sales_df)
        
        return optimizer
    
    def save_results_to_s3(self, optimizer, timestamp=None):
        """
        Save optimization results back to S3
        
        Args:
            optimizer: InventoryOptimizer instance
            timestamp: Optional timestamp for versioning
        
        Returns:
            List of uploaded files
        """
        if timestamp is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        print(f"\n{'='*70}")
        print("SAVING RESULTS TO S3")
        print(f"{'='*70}")
        
        uploaded_files = []
        
        # Save optimization results
        results_key = f'outputs/optimization_results_{timestamp}.csv'
        self.s3_loader.upload_csv(optimizer.optimization_results, results_key)
        uploaded_files.append(results_key)
        
        # Save EOQ results
        eoq_key = f'outputs/eoq_results_{timestamp}.csv'
        self.s3_loader.upload_csv(optimizer.eoq_results, eoq_key)
        uploaded_files.append(eoq_key)
        
        # Save ROP results
        rop_key = f'outputs/rop_results_{timestamp}.csv'
        self.s3_loader.upload_csv(optimizer.rop_results, rop_key)
        uploaded_files.append(rop_key)
        
        # Save recommendations
        recommendations = optimizer.get_recommendations()
        rec_key = f'outputs/recommendations_{timestamp}.csv'
        self.s3_loader.upload_csv(recommendations, rec_key)
        uploaded_files.append(rec_key)
        
        # Save metadata
        metadata = {
            'timestamp': timestamp,
            'processed_at': datetime.now().isoformat(),
            'total_cost': float(optimizer.optimization_results['total_annual_cost'].sum()),
            'products_analyzed': len(optimizer.optimization_results),
            'files_saved': uploaded_files
        }
        
        metadata_key = f'outputs/metadata_{timestamp}.json'
        try:
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=metadata_key,
                Body=json.dumps(metadata, indent=2)
            )
            uploaded_files.append(metadata_key)
            print(f"✓ Saved metadata")
        except Exception as e:
            print(f"✗ Error saving metadata: {e}")
        
        return uploaded_files
    
    def get_latest_results(self):
        """
        Get the latest optimization results from S3
        
        Returns:
            DataFrame with latest results
        """
        # List all optimization result files
        files = self.list_new_files(prefix='outputs/')
        
        optimization_files = [f for f in files if 'optimization_results_' in f['Key']]
        
        if not optimization_files:
            print("No optimization results found in S3")
            return None
        
        # Get the most recent file
        latest_file = optimization_files[0]['Key']
        print(f"Loading latest results from: {latest_file}")
        
        return self.s3_loader.load_file(latest_file)

def run_streaming_pipeline(bucket_name='retail-inventory-optimization-data'):
    """
    Execute complete streaming pipeline
    
    This function:
    1. Monitors S3 for new data
    2. Loads streaming data
    3. Runs optimization
    4. Saves results back to S3
    """
    
    print("\n" + "="*70)
    print("RETAIL INVENTORY OPTIMIZATION - STREAMING PIPELINE")
    print("="*70)
    
    # Initialize pipeline
    pipeline = StreamingDataPipeline(bucket_name=bucket_name)
    
    # Check for new files
    print("\nChecking for new data files...")
    new_files = pipeline.list_new_files(prefix='data/')
    
    if not new_files:
        print("✗ No data files found in S3")
        return None
    
    print(f"✓ Found {len(new_files)} file(s):")
    for f in new_files:
        print(f"  • {f['Key']} ({f['Size']} bytes)")
    
    # Load data
    products_df, sales_df, inventory_df = pipeline.load_streaming_data(
        sales_file='data/sales.csv',
        products_file='data/products.csv',
        inventory_file='data/inventory.csv'
    )
    
    if sales_df is None:
        print("✗ Failed to load data")
        return None
    
    # Process streaming data
    optimizer = pipeline.process_streaming_data(products_df, sales_df)
    
    # Save results
    uploaded = pipeline.save_results_to_s3(optimizer)
    
    print(f"\n✓ Successfully saved {len(uploaded)} file(s) to S3")
    for file in uploaded:
        print(f"  • {file}")
    
    # Display summary
    print(f"\n{'='*70}")
    print("OPTIMIZATION SUMMARY")
    print(f"{'='*70}")
    print(f"Total Annual Cost: ${optimizer.optimization_results['total_annual_cost'].sum():,.2f}")
    print(f"Products Analyzed: {len(optimizer.optimization_results)}")
    print(f"Results saved to: s3://{bucket_name}/outputs/")
    
    return optimizer

if __name__ == '__main__':
    optimizer = run_streaming_pipeline()
