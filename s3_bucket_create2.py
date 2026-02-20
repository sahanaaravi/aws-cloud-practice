import boto3
client = boto3.client('s3')
response = client.create_bucket(
    Bucket='slk66bucket',
    ACL = 'private')
print(response)
