"""
AWS S3 Data Loader
Reads retail inventory data from AWS S3 bucket
Supports CSV, JSON, and Parquet formats
"""

import boto3
import pandas as pd
import os
from io import BytesIO, StringIO
import json
from botocore.exceptions import ClientError, NoCredentialsError

class S3DataLoader:
    """
    Load retail inventory data from AWS S3
    """
    
    def __init__(self, bucket_name, region_name='us-east-1', aws_access_key_id=None, aws_secret_access_key=None):
        """
        Initialize S3 client
        
        Args:
            bucket_name: S3 bucket name (e.g., 'retail-stream-data-project')
            region_name: AWS region (default: us-east-1)
            aws_access_key_id: AWS access key (optional, uses credentials file if not provided)
            aws_secret_access_key: AWS secret key (optional, uses credentials file if not provided)
        """
        self.bucket_name = bucket_name
        self.region_name = region_name
        
        try:
            if aws_access_key_id and aws_secret_access_key:
                # Using provided credentials
                self.s3_client = boto3.client(
                    's3',
                    region_name=region_name,
                    aws_access_key_id=aws_access_key_id,
                    aws_secret_access_key=aws_secret_access_key
                )
            else:
                # Using default credentials (from ~/.aws/credentials or IAM role)
                self.s3_client = boto3.client('s3', region_name=region_name)
            
            # Test connection
            self.s3_client.head_bucket(Bucket=bucket_name)
            print(f"✓ Connected to S3 bucket: {bucket_name}")
            
        except NoCredentialsError:
            raise Exception(
                "AWS credentials not found. Please configure credentials using:\n"
                "  aws configure\n"
                "Or set AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY environment variables"
            )
        except ClientError as e:
            raise Exception(f"Error accessing S3 bucket '{bucket_name}': {e}")
    
    def list_files(self, prefix=''):
        """
        List all files in bucket with optional prefix
        
        Args:
            prefix: S3 path prefix (e.g., 'data/', 'retail-inventory/')
        
        Returns:
            List of file keys in the bucket
        """
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix
            )
            
            if 'Contents' not in response:
                return []
            
            files = [obj['Key'] for obj in response['Contents'] if not obj['Key'].endswith('/')]
            return files
        except ClientError as e:
            print(f"Error listing files: {e}")
            return []
    
    def load_csv(self, file_key):
        """
        Load CSV file from S3
        
        Args:
            file_key: S3 file path (e.g., 'data/products.csv')
        
        Returns:
            pandas DataFrame
        """
        try:
            response = self.s3_client.get_object(Bucket=self.bucket_name, Key=file_key)
            df = pd.read_csv(response['Body'])
            print(f"✓ Loaded CSV: {file_key} ({len(df)} rows)")
            return df
        except ClientError as e:
            print(f"Error loading CSV '{file_key}': {e}")
            return None
    
    def load_json(self, file_key):
        """
        Load JSON file from S3
        
        Args:
            file_key: S3 file path (e.g., 'data/products.json')
        
        Returns:
            pandas DataFrame (if JSON is array of objects) or dict (if single object)
        """
        try:
            response = self.s3_client.get_object(Bucket=self.bucket_name, Key=file_key)
            data = json.loads(response['Body'].read().decode('utf-8'))
            
            # If it's a list of dicts, convert to DataFrame
            if isinstance(data, list):
                df = pd.DataFrame(data)
                print(f"✓ Loaded JSON: {file_key} ({len(df)} records)")
                return df
            else:
                print(f"✓ Loaded JSON: {file_key}")
                return data
        except ClientError as e:
            print(f"Error loading JSON '{file_key}': {e}")
            return None
    
    def load_parquet(self, file_key):
        """
        Load Parquet file from S3
        
        Args:
            file_key: S3 file path (e.g., 'data/products.parquet')
        
        Returns:
            pandas DataFrame
        """
        try:
            response = self.s3_client.get_object(Bucket=self.bucket_name, Key=file_key)
            df = pd.read_parquet(BytesIO(response['Body'].read()))
            print(f"✓ Loaded Parquet: {file_key} ({len(df)} rows)")
            return df
        except ClientError as e:
            print(f"Error loading Parquet '{file_key}': {e}")
            return None
    
    def load_file(self, file_key, file_type='auto'):
        """
        Auto-detect and load file based on extension
        
        Args:
            file_key: S3 file path
            file_type: 'csv', 'json', 'parquet', or 'auto' (detect from extension)
        
        Returns:
            pandas DataFrame or dict
        """
        if file_type == 'auto':
            if file_key.endswith('.csv'):
                return self.load_csv(file_key)
            elif file_key.endswith('.json'):
                return self.load_json(file_key)
            elif file_key.endswith('.parquet') or file_key.endswith('.pq'):
                return self.load_parquet(file_key)
            else:
                raise ValueError(f"Unknown file type for '{file_key}'. Specify file_type explicitly.")
        else:
            if file_type.lower() == 'csv':
                return self.load_csv(file_key)
            elif file_type.lower() == 'json':
                return self.load_json(file_key)
            elif file_type.lower() == 'parquet':
                return self.load_parquet(file_key)
            else:
                raise ValueError(f"Unsupported file type: {file_type}")
    
    def upload_csv(self, df, file_key):
        """
        Upload pandas DataFrame as CSV to S3
        
        Args:
            df: pandas DataFrame
            file_key: S3 destination path (e.g., 'outputs/results.csv')
        
        Returns:
            True if successful, False otherwise
        """
        try:
            csv_buffer = StringIO()
            df.to_csv(csv_buffer, index=False)
            
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=file_key,
                Body=csv_buffer.getvalue()
            )
            print(f"✓ Uploaded CSV to S3: {file_key}")
            return True
        except ClientError as e:
            print(f"Error uploading CSV: {e}")
            return False
    
    def upload_parquet(self, df, file_key):
        """
        Upload pandas DataFrame as Parquet to S3
        
        Args:
            df: pandas DataFrame
            file_key: S3 destination path (e.g., 'outputs/results.parquet')
        
        Returns:
            True if successful, False otherwise
        """
        try:
            parquet_buffer = BytesIO()
            df.to_parquet(parquet_buffer, index=False)
            
            self.s3_client.put_object(
                Bucket=self.bucket_name,
                Key=file_key,
                Body=parquet_buffer.getvalue()
            )
            print(f"✓ Uploaded Parquet to S3: {file_key}")
            return True
        except ClientError as e:
            print(f"Error uploading Parquet: {e}")
            return False
    
    def load_multiple_files(self, prefix='', file_type='auto'):
        """
        Load multiple files from a prefix directory
        
        Args:
            prefix: S3 path prefix (e.g., 'data/')
            file_type: 'csv', 'json', 'parquet', or 'auto'
        
        Returns:
            Dictionary of dataframes {filename: dataframe}
        """
        files = self.list_files(prefix)
        dataframes = {}
        
        for file_key in files:
            filename = file_key.split('/')[-1]
            df = self.load_file(file_key, file_type)
            if df is not None:
                dataframes[filename] = df
        
        return dataframes

def load_retail_data_from_s3(bucket_name, prefix='', region='us-east-1'):
    """
    Convenience function to load standard retail inventory files from S3
    
    Expected files in S3:
    - products.csv (or .parquet)
    - sales.csv (or .parquet)
    - inventory.csv (or .parquet)
    
    Args:
        bucket_name: S3 bucket name
        prefix: S3 path prefix (e.g., 'data/')
        region: AWS region
    
    Returns:
        Tuple of (products_df, sales_df, inventory_df)
    """
    loader = S3DataLoader(bucket_name, region_name=region)
    
    print("\nLoading retail data from S3...")
    print(f"Bucket: {bucket_name}, Prefix: {prefix}\n")
    
    products_df = None
    sales_df = None
    inventory_df = None
    
    # Try different formats
    for fmt in ['csv', 'parquet']:
        products_file = f"{prefix}products.{fmt}".lstrip('/')
        sales_file = f"{prefix}sales.{fmt}".lstrip('/')
        inventory_file = f"{prefix}inventory.{fmt}".lstrip('/')
        
        try:
            products_df = loader.load_file(products_file, file_type='auto')
            sales_df = loader.load_file(sales_file, file_type='auto')
            inventory_df = loader.load_file(inventory_file, file_type='auto')
            
            if products_df is not None and sales_df is not None and inventory_df is not None:
                break
        except:
            continue
    
    if products_df is None:
        raise Exception(f"Could not find retail data files in S3://{bucket_name}/{prefix}")
    
    return products_df, sales_df, inventory_df

if __name__ == '__main__':
    # Example usage
    try:
        loader = S3DataLoader(bucket_name='retail-stream-data-project')
        
        # List files
        files = loader.list_files(prefix='data/')
        print(f"Files in bucket: {files}")
        
        # Load data
        products = loader.load_file('data/products.csv')
        sales = loader.load_file('data/sales.parquet')
        
    except Exception as e:
        print(f"Error: {e}")
