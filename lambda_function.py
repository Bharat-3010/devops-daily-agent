import json
from datetime import datetime


def lambda_handler(event, context):

    message = {
        "message": "DevOps Daily Agent is running!",
        "timestamp": datetime.utcnow().isoformat(),
        "tip": "Automate repetitive tasks to improve reliability and reduce manual errors."
    }

    return {
        "statusCode": 200,
        "body": json.dumps(message)
    }

import json
from datetime import datetime


def lambda_handler(event, context):

    message = {
        "message": "DevOps Daily Agent is running!",
        "timestamp": datetime.utcnow().isoformat(),
        "tip": "Automate repetitive tasks to improve reliability and reduce manual errors."
    }

    return {
        "statusCode": 200,
        "body": json.dumps(message)
    }
