import boto3
import json
import time

# -------------------------------
# CONFIGURATION
# -------------------------------
REGION = "us-east-1"
QUEUE_URL = "https://sqs.us-east-1.amazonaws.com/128331472188/closecrm-lead-dlq"
WAIT_TIME = 2  # seconds between retries when queue is empty

# -------------------------------
# INITIALIZE CLIENT
# -------------------------------
sqs = boto3.client("sqs", region_name=REGION)

def delete_messages():
    while True:
        # Receive up to 1 message at a time
        response = sqs.receive_message(
            QueueUrl=QUEUE_URL,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=2,           # short poll, can set to 10-20 if you prefer
            VisibilityTimeout=30         # ensure we have enough time to delete
        )

        messages = response.get("Messages", [])
        if not messages:
            print("✅ No more messages in queue.")
            break

        for msg in messages:
            body = msg["Body"]
            handle = msg["ReceiptHandle"]

            print("\n🧾 Message received:")
            try:
                parsed = json.loads(body)
                print(json.dumps(parsed, indent=2))
            except Exception:
                print(body)

            # Confirm delete
            try:
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=handle
                )
                print("🗑️  Deleted message successfully.")
            except Exception as e:
                print(f"❌ Delete failed: {e}")

        time.sleep(WAIT_TIME)

if __name__ == "__main__":
    delete_messages()
