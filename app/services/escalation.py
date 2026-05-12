import json
from datetime import datetime

FILE_NAME = "app/data/escalations.json"


def save_escalation(name, phone):

    data = {
        "name": name,
        "phone": phone,
        "timestamp": str(datetime.now())
    }

    with open(FILE_NAME, "a") as file:
        file.write(json.dumps(data) + "\n")
