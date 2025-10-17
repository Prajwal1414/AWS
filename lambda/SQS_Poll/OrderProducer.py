import json
import boto3
import uuid
from datetime import datetime

sqs = boto3.client('sqs')
region = YOUR_RESOURCES_REGION
accountId = YOUR_AWS_ACCOUNT_ID
QUEUE_URL = f'https://sqs.{region}.amazonaws.com/{accountId}/order-processing-queue.fifo'

def lambda_handler(event, context):
    try:
        if 'body' in event:
            body = json.loads(event['body'])
        else:
            body = event
        
        if not body.get('customerId') or not body.get('items'):
            return {
                'statusCode': 400,
                'body': json.dumps({'error': 'Missing required fields'})
            }
        
        order = {
            'orderId': str(uuid.uuid4()),
            'customerId': body['customerId'],
            'items': body['items'],
            'totalAmount': body.get('totalAmount', 0),
            'timestamp': datetime.utcnow().isoformat(),
            'status': 'pending'
        }
        
        response = sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageGroupId='order-processing.fifo',
            MessageDeduplicationId=order['orderId'],
            MessageBody=json.dumps(order),
            MessageAttributes={
                'OrderType': {
                    'StringValue': body.get('orderType', 'standard'),
                    'DataType': 'String'
                },
                'Priority': {
                    'StringValue': body.get('priority', 'normal'),
                    'DataType': 'String'
                }
            }
        )
        
        return {
            'statusCode': 202,
            'body': json.dumps({
                'message': 'Order accepted for processing',
                'orderId': order['orderId'],
                'messageId': response['MessageId']
            })
        }
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': 'Internal server error'})
        }
