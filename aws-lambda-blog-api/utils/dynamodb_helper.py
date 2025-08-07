import boto3

dynamodb = boto3.resource('dynamodb')

def get_table(table_name):
    return dynamodb.Table(table_name)

def insert_blog_post(table, blog_id, title, content, timestamp):
    return table.put_item(
        Item={
            'id': blog_id,
            'title': title,
            'content': content,
            'createdAt': timestamp
        }
    )
