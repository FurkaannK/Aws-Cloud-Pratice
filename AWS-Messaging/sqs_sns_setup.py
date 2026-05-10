import boto3

sqs = boto3.resource('sqs')

sns = boto3.client('sns')

session = boto3.Session(
    aws_access_key_id='test',
    aws_secret_access_key='test',
    region_name='us-west-2'
)

session_sqs = session.resource('sqs')
session_sns = session.client('sns')