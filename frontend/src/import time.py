import time
import random
import requests
from datetime import datetime
import json

SHEET_URL = "PASTE_YOUR_WEB_APP_URL_HERE"

while True:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    temperature = random.randint(60, 100)

    if temperature > 85:
        alarm_name = "High_Temperature"
        priority = "CRITICAL"
        state = "ACTIVE"
    else:
        alarm_name = "Normal_Temperature"
        priority = "LOW"
        state = "CLEAR"

    payload = {
        "timestamp": timestamp,
        "alarm_name": alarm_name,
        "priority": priority,
        "state": state
    }

    requests.post(SHEET_URL, data=json.dumps(payload))
    print(payload)

    time.sleep(5)