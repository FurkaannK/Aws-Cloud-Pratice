import boto3

dynamodb = boto3.resource('dynamodb')  # Initialize the DynamoDB service


# Create a table with Provisioned Throughput and a composite primary key
table_provisioned = dynamodb.create_table(
    TableName='Users',

    KeySchema=[
        {'AttributeName': 'username', 'KeyType': 'HASH'},  # Partition key
        {'AttributeName': 'signup_date', 'KeyType': 'RANGE'}  # Sort key
    ],

    AttributeDefinitions=[
        {'AttributeName': 'username', 'AttributeType': 'S'},  # String type
        {'AttributeName': 'signup_date', 'AttributeType': 'S'}  # String type
    ],

    ProvisionedThroughput={'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}  # Specify capacity
)

waiter = dynamodb.meta.client.get_waiter("table_exists")
waiter.wait(TableName="Products", WaiterConfig={"MaxAttempts": 10, "Delay": 2})

customers_table = dynamodb.create_table(
    TableName="Customers",

    KeySchema=[
        {
            "AttributeName": "customer_id",
            "KeyType": "HASH"
        }
    ],

    AttributeDefinitions=[
        {
            "AttributeName": "customer_id",
            "AttributeType": "S"
        }
    ],

    BillingMode="PAY_PER_REQUEST"
)

customers_table.wait_until_exists()

for table in dynamodb.tables.all():
    print(table.name)
    
print("Table 'Users' has been created.")
print("Table status:", table_provisioned.table_status)