import json, boto3, os, datetime
s3 = boto3.client('s3')
BUCKET = os.environ['BUCKET']

def lambda_handler(event, context):
    # API Gateway passes event as a dict with body string
    body = event.get('body', '{}')
    data = json.loads(body)
    
    # Generate filename with timestamp
    ts = datetime.datetime.utcnow().strftime('%Y%m%dT%H%M%S')
    key = f"close_leads/{ts}.json"
    
    # Upload to S3
    s3.put_object(
        Bucket=BUCKET,
        Key=key,
        Body=json.dumps(data, indent=2),
        ContentType='application/json'
    )
    
    print(f"Saved webhook payload to s3://{BUCKET}/{key}")
    
    # Always respond 200 OK so Close knows it worked
    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Webhook received"})
    }
