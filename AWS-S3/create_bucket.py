import boto3

s3_resource = boto3.resource('s3')

s3_resource.create_bucket(Bucket='bucket1')

s3_resource.create_bucket(
    Bucket='bucket2',
    CreateBucketConfiguration={'LocationConstraint': 'us-west-2'}
)
    
s3_resource.create_bucket(
    Bucket='bucket3',
    CreateBucketConfiguration={'LocationConstraint': 'eu-central-1'}
)

print("Buckets before deletion:")
for bucket in s3_resource.buckets.all():
    print(bucket.name)

s3_resource.Bucket('bucket1').delete()

print("\nBuckets after deletion:")
for bucket in s3_resource.buckets.all():
    print(bucket.name)
