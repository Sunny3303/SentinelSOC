import os
import time

LOG_DIR = "logs"

def collect_logs():

    files = {}

    # Open all log files
    for filename in os.listdir(LOG_DIR):

        path = os.path.join(LOG_DIR, filename)

        print(f"[INFO] Monitoring: {path}")

        file = open(path, "r")

        # IMPORTANT:
        # Start from beginning temporarily for testing
        file.seek(0)

        files[filename] = file

    while True:

        for filename, file in files.items():

            line = file.readline()

            if line:

                print(f"[DEBUG] New Log Found: {line.strip()}")

                yield filename, line.strip()

        time.sleep(1)