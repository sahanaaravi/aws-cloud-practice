# This script deletes non-empy S3 bucket using boto3 library.
import boto3
s3 = boto3.client('s3') # this is script for test for boto3
bucket_name = 'slk55bucket' # this is script for test for boto3
response = s3.list_objects_v2(Bucket=bucket_name) # this is script for test for boto3
if 'Contents' in response:
    for obj in response['Contents']:
        s3.delete_object(Bucket=bucket_name, Key=obj['Key']) # this is script for test for boto3    
response = s3.delete_bucket(Bucket=bucket_name) # this is script for test for boto3
print(response) # it delete the entire slk55bucket -- s3bucket which has some files in it
