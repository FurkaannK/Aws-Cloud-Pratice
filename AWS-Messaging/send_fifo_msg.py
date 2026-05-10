import boto3
import json
from datetime import datetime

sqs = boto3.resource('sqs')

# Create FIFO Queue
queue = sqs.create_queue(
    QueueName='student_queue.fifo',
    Attributes={
        'FifoQueue': 'true',
        'ContentBasedDeduplication': 'true'
    }
)

# First message
response1 = queue.send_message(
    MessageBody=json.dumps({
        'id': 101,
        'name': 'Furkan',
        'course': 'Cloud Computing',
        'timestamp': str(datetime.now())
    }),
    MessageGroupId='Code1'
)

# Second message
response2 = queue.send_message(
    MessageBody=json.dumps({
        'id': 102,
        'name': 'John',
        'course': 'Machine Learning',
        'timestamp': str(datetime.now())
    }),
    MessageGroupId='Code1'
)

print("First Message ID:", response1['MessageId'])
print("Second Message ID:", response2['MessageId'])
print("Messages successfully sent to FIFO queue.")