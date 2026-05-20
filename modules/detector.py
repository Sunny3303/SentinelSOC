import re

# Dictionary to track failed login attempts
failed_attempts = {}

def detect_threat(source, log):

    alerts = []

    # Extract IP address from log
    ip_match = re.search(r'(?:\d{1,3}\.){3}\d{1,3}', log)

    ip = ip_match.group() if ip_match else "Unknown"

    # ==============================
    # Brute Force Detection
    # ==============================
    if "Failed login" in log or "Failed password" in log:

        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

        # Trigger alert after 3 failed attempts
        if failed_attempts[ip] >= 3:

            alerts.append({
                "type": "Brute Force Attack",
                "severity": "High",
                "source": source,
                "ip": ip,
                "mitre": "T1110"
            })

    # ==============================
    # Privilege Escalation Detection
    # ==============================
    if "Privilege escalation" in log or "sudo" in log:

        alerts.append({
            "type": "Privilege Escalation",
            "severity": "Critical",
            "source": source,
            "ip": ip,
            "mitre": "T1068"
        })

    # ==============================
    # Network Reconnaissance Detection
    # ==============================
    if "nmap scan" in log:

        alerts.append({
            "type": "Network Reconnaissance",
            "severity": "Medium",
            "source": source,
            "ip": ip,
            "mitre": "T1046"
        })

    return alerts