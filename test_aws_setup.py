"""
Quick AWS S3 Test
Verify your AWS credentials work with Python
"""

import boto3
from botocore.exceptions import ClientError, NoCredentialsError

def test_aws_connection():
    """Test AWS connection and S3 access"""
    
    print("Testing AWS Setup...")
    print("=" * 60)
    
    # Configuration
    BUCKET_NAME = 'retail-inventory-optimization-data'
    REGION = 'us-east-1'
    
    try:
        # Test 1: Check AWS credentials
        print("\n1. Checking AWS credentials...")
        sts = boto3.client('sts', region_name=REGION)
        identity = sts.get_caller_identity()
        print(f"   ✓ Credentials valid!")
        print(f"   Account: {identity['Account']}")
        print(f"   User ARN: {identity['Arn']}")
        
        # Test 2: Connect to S3
        print(f"\n2. Connecting to S3 bucket: {BUCKET_NAME}")
        s3 = boto3.client('s3', region_name=REGION)
        s3.head_bucket(Bucket=BUCKET_NAME)
        print(f"   ✓ Connected to S3 bucket!")
        
        # Test 3: List files in bucket
        print(f"\n3. Listing files in bucket...")
        response = s3.list_objects_v2(Bucket=BUCKET_NAME)
        
        if 'Contents' in response:
            files = [obj['Key'] for obj in response['Contents']]
            print(f"   ✓ Found {len(files)} file(s):")
            for f in files[:5]:  # Show first 5
                print(f"     • {f}")
            if len(files) > 5:
                print(f"     ... and {len(files) - 5} more")
        else:
            print(f"   ℹ Bucket is empty (no files yet)")
        
        # Test 4: Check for data folder
        print(f"\n4. Checking for 'data' folder...")
        data_files = [obj['Key'] for obj in response.get('Contents', []) if obj['Key'].startswith('data/')]
        if data_files:
            print(f"   ✓ Found {len(data_files)} file(s) in data/ folder")
        else:
            print(f"   ℹ No files in data/ folder yet")
        
        print("\n" + "=" * 60)
        print("✓ ALL TESTS PASSED!")
        print(f"\nBucket: {BUCKET_NAME}")
        print(f"Region: {REGION}")
        print("Ready to upload and load data!")
        print("=" * 60)
        
        return True
        
    except NoCredentialsError:
        print("\n✗ ERROR: AWS credentials not found!")
        print("Solution: Configure AWS credentials using AWS Console or aws configure")
        return False
        
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'NoSuchBucket':
            print(f"\n✗ ERROR: Bucket '{BUCKET_NAME}' not found or doesn't exist")
            print("Solution: Check bucket name spelling or create the bucket in AWS Console")
        else:
            print(f"\n✗ ERROR: {error_code}")
            print(f"Details: {e.response['Error']['Message']}")
        return False
        
    except Exception as e:
        print(f"\n✗ ERROR: {str(e)}")
        return False

if __name__ == '__main__':
    success = test_aws_connection()
    exit(0 if success else 1)
