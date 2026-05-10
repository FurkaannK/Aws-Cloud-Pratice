import boto3

sqs = boto3.resource('sqs')

queue_name = 'StandardQueue'

# Creating the Standard Queue
queue = sqs.create_queue(
    QueueName=queue_name,
    Attributes={
        'VisibilityTimeout': '45',
        'DelaySeconds': '5',
        'MaximumMessageSize': '262144', 
        'MessageRetentionPeriod': '86400',  
        'ReceiveMessageWaitTimeSeconds': '20'
    }
)

print("Standard Queue URL:", queue.url)