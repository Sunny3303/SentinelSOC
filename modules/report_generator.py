from datetime import datetime

def generate_report(alert):

    # Create unique filename using timestamp
    filename = f"reports/incidents/{datetime.now().timestamp()}.txt"

    with open(filename, "w") as file:

        file.write("========== SentinelSOC Incident Report ==========\n\n")

        file.write(f"Threat Type : {alert['type']}\n")
        file.write(f"Severity    : {alert['severity']}\n")
        file.write(f"Source      : {alert['source']}\n")

        # IP may not exist in every alert
        file.write(f"IP Address  : {alert.get('ip', 'N/A')}\n")

        file.write(f"MITRE ID    : {alert['mitre']}\n")

        file.write(f"Timestamp   : {alert['timestamp']}\n")

        file.write("\n================================================\n")

    print("[+] Incident Report Generated")