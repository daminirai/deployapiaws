import json

def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "hello world",
            "new_attribute": "I am a linear deployment"
            # "location": ip.text.replace("\n", "")
        }),
    }
