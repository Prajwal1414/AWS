import json
import boto3
import os
from PIL import Image
from io import BytesIO

s3 = boto3.client('s3')
def lambda_handler(event, context):

    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    response = s3.get_object(Bucket = bucket, Key = key);
    imageData = response['Body'].read()

    image = Image.open(BytesIO(imageData))
    image.thumbnail((200,200))

    buffer = BytesIO()
    image.save(buffer, format=image.format)
    buffer.seek()

    thumbnail_key = key
    s3.put_object(
        Bucket='original-thumbnail-photos',
        Key=thumbnail_key,
        Body=buffer,
        ContentType=response['ContentType'],
    )

    return {
        'statusCode': 200,
        'body': f'Thumbnail created at: {thumbnail_key}'
    }