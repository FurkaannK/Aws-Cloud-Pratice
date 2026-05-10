import boto3

sqs = boto3.resource('sqs')

fifo_queue_name = 'FIFOQueue'

# Creating the FIFO queue
queue = sqs.create_queue(
    QueueName=fifo_queue_name,
    Attributes={
        'FifoQueue': 'true',
        'VisibilityTimeout': '45',
        'DelaySeconds': '5',
        'MaximumMessageSize': '262144',  
        'MessageRetentionPeriod': '86400',  
        'ContentBasedDeduplication': 'true',
        'ReceiveMessageWaitTimeSeconds': '20'
    }
)

print("FIFO Queue URL:", queue.url)