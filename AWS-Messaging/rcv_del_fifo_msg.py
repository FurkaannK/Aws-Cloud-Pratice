import boto3

sqs = boto3.resource('sqs')

queue = sqs.create_queue(
    QueueName='student_queue.fifo',
    Attributes={
        'FifoQueue': 'true',
        'ContentBasedDeduplication': 'true'
    }
)

queue.send_message(
    MessageBody='First Message',
    MessageGroupId='Code1'
)

queue.send_message(
    MessageBody='Second Message',
    MessageGroupId='Code1'
)

messages = queue.receive_messages(
    MaxNumberOfMessages=2,
    WaitTimeSeconds=20
)

for msg in messages:
    print("Received:", msg.body)

    msg.delete()
    print("Message deleted.")
    