import boto3

# Setup our SNS resource
sns = boto3.resource('sns')

# Create the SNS topic
topic = sns.create_topic(
    Name='MyDemoTopic'
)

# Get the topic ARN
topic_arn = topic.arn

# Setup an SQS resource
sqs = boto3.resource('sqs')

# Create a new SQS queue
queue = sqs.create_queue(
    QueueName='MyDemoQueue',
)

# Get the queue URL and ARN
queue_url = queue.url
queue_arn = queue.attributes.get('QueueArn')

# Subscribe the SQS queue to the SNS topic using topic object
subscription = topic.subscribe(
    Protocol='sqs',
    Endpoint=queue_arn,
    ReturnSubscriptionArn=True
)

# Publish a message to the SNS topic using topic object
message = topic.publish(
    Message='Hello from MyDemoTopic!',
)

# Receive message from the SQS queue using queue object
messages = queue.receive_messages(
    WaitTimeSeconds=10,
    MaxNumberOfMessages=10,
)

# Print out the messages
for message in messages:
    print(message.body)



'''

import boto3

# Initialize Boto3 resource for SNS and SQS
sns = boto3.resource('sns')
sqs = boto3.resource('sqs')

# Create the first SQS queue
queue_1 = sqs.create_queue(QueueName='MySQSQueue')

# Get the ARN of the SQS queue
queue_arn_1 = queue_1.attributes.get('QueueArn')

# Create the SNS topic
topic = sns.create_topic(Name='MySNSTopic')
topic_arn = topic.arn

# Subscribe the first queue to the topic
topic.subscribe(Protocol='sqs', Endpoint=queue_arn_1)

# Create the second queue
queue_2 = sqs.create_queue(QueueName='MySQSQueue2')
queue_arn_2 = queue_2.attributes.get('QueueArn')
# Subscribe the second queue to the topic

topic.subscribe(
    Protocol='sqs',
    Endpoint=queue_arn_2
)

# Send an SNS notification
topic.publish(Message='Hello World!')

# Read the message from the first queue with long polling for 10s
messages = queue_1.receive_messages(WaitTimeSeconds=10)

for message in messages:
    print(message.body)

messages = queue_2.receive_messages(WaitTimeSeconds=10)

for msg in messages:
    print(msg.body)

'''
