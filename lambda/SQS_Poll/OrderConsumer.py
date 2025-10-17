import json
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Orders')

def lambda_handler(event, context):
    successful = []
    failed = []
    
    for record in event['Records']:
        try:
            order = json.loads(record['body'])
            order_id = order['orderId']
            
            print(f"Processing order: {order_id}")
            
            processing_result = process_order(order)
            
            if processing_result['success']:
                order['status'] = 'processed'
                order['processedAt'] = datetime.utcnow().isoformat()
                
                table.put_item(Item=order)
                
                successful.append(order_id)
                print(f"Order {order_id} processed successfully")
            else:
                raise Exception(f"Processing failed: {processing_result['error']}")
                
        except Exception as e:
            print(f"Error processing order: {str(e)}")
            failed.append({
                'itemIdentifier': record['messageId'],
                'error': str(e)
            })
    
    if failed:
        return {
            'batchItemFailures': [
                {'itemIdentifier': f['itemIdentifier']} for f in failed
            ]
        }
    
    return {
        'statusCode': 200,
        'body': json.dumps({
            'processed': len(successful),
            'failed': len(failed)
        })
    }

def process_order(order):
    """
    Simulate order processing logic
    Add your business logic here:
    - Check inventory
    - Validate payment
    - Calculate shipping
    """
    try:
        items = order.get('items', [])
        total = sum(item.get('price', 0) * item.get('quantity', 1) for item in items)
        
        if total <= 0:
            return {'success': False, 'error': 'Invalid order total'}
        
        return {'success': True, 'total': total}
        
    except Exception as e:
        return {'success': False, 'error': str(e)}
