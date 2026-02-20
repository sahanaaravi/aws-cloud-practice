import boto3
client = boto3.client('s3')
response = client.create_bucket(
    Bucket='slk44bucket',
    ACL = 'private')
print(response)