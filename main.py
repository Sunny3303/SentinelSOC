from modules.collector import collect_logs
from modules.detector import detect_threat
from modules.alert_manager import save_alert
from modules.report_generator import generate_report

print("SentinelSOC Started...")

for source, log in collect_logs():

    print(f"[LOG] {source}: {log}")

    alerts = detect_threat(source, log)

    for alert in alerts:

        # Save alert
        save_alert(alert)

        # Generate incident report
        generate_report(alert)