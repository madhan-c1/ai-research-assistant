import json
import datetime

def log(event, data):
    print(json.dumps({
        "timestamp": str(datetime.datetime.utcnow()),
        "event": event,
        "data": data
    }))