import json
from datetime import datetime

# Alert storage file
ALERT_FILE = "alerts/alerts.json"

def save_alert(alert):

    # Add timestamp
    alert["timestamp"] = str(datetime.now())

    # Save alert into JSON file
    with open(ALERT_FILE, "a") as file:

        file.write(json.dumps(alert) + "\n")

    # Print alert in terminal
    print("[ALERT]", alert)