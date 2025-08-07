import json
import uuid
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Blogs')  

def lambda_handler(event, context):
    try:
        body = json.loads(event['body'])
        blog_id = str(uuid.uuid4())
        title = body.get('title')
        content = body.get('content')
        timestamp = datetime.utcnow().isoformat()

        table.put_item(
            Item={
                'id': blog_id,
                'title': title,
                'content': content,
                'createdAt': timestamp
            }
        )

        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'Blog created', 'id': blog_id}),
            'headers': {
                'Content-Type': 'application/json'
            }
        }

    except Exception as e:
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)}),
            'headers': {
                'Content-Type': 'application/json'
            }
        }
