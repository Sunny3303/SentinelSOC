# SentinelSOC

Advanced SIEM-Based Log Monitoring and Threat Detection Platform — monitors multi-environment security logs in real time, detects suspicious behavior using SIEM-style rules, maps attacker activity to MITRE ATT&CK techniques, and generates automated incident reports through a live SOC dashboard.

```text
███████╗███████╗███╗   ██╗████████╗██╗███╗   ██╗███████╗██╗
██╔════╝██╔════╝████╗  ██║╚══██╔══╝██║████╗  ██║██╔════╝██║
███████╗█████╗  ██╔██╗ ██║   ██║   ██║██╔██╗ ██║█████╗  ██║
╚════██║██╔══╝  ██║╚██╗██║   ██║   ██║██║╚██╗██║██╔══╝  ██║
███████║███████╗██║ ╚████║   ██║   ██║██║ ╚████║███████╗███████╗
╚══════╝╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝

 ███████╗ ██████╗  ██████╗
 ██╔════╝██╔═══██╗██╔════╝
 ███████╗██║   ██║██║
 ╚════██║██║   ██║██║
 ███████║╚██████╔╝╚██████╗
 ╚══════╝ ╚═════╝  ╚═════╝
```

---

# Features

- Real-time multi-source log monitoring across simulated Windows, Linux, and attacker environments
- SIEM-style detection engine for brute-force attacks, privilege escalation, and reconnaissance activity
- MITRE ATT&CK mapping for detected adversarial techniques
- Automated incident report generation with structured forensic evidence
- Flask-based SOC dashboard for live alert visualization
- JSON-based alert pipeline and incident storage
- Automated attack simulator for generating continuous SOC traffic
- Modular architecture designed for future expansion (SQLite, email alerts, GeoIP, ML detection)

---

# Detection Categories

| ID | Category | Detection Logic | MITRE ATT&CK |
|----|----------|----------------|---------------|
| A | Authentication Abuse | Failed login spikes / brute-force attempts | T1110 |
| B | Privilege Escalation | Suspicious sudo usage / admin privilege escalation | T1068 |
| C | Reconnaissance | Nmap scanning activity | T1046 |

---

# Quick Start

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/SentinelSOC.git
cd SentinelSOC
```

---

# Create Virtual Environment

## Windows

```powershell
python -m venv venv
venv\Scripts\activate
```

## Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Start SentinelSOC Engine

```bash
python main.py
```

---

# Start Dashboard

Open another terminal:

```bash
cd dashboard
python app.py
```

Dashboard URL:

```text
http://127.0.0.1:5000
```

---

# Start Automatic Attack Simulation

Open third terminal:

```bash
python simulate_logs.py
```

---

# Architecture

```text
simulate_logs.py
        │
        ▼
┌────────────────────┐
│   Log Generator    │  Simulates Windows/Linux/Kali attack logs
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│   Collector        │  Reads log files continuously in real time
│   Engine           │  Multi-source log monitoring
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│   Detection        │  SIEM-style threat analysis engine
│   Engine           │  Brute force, privilege escalation,
│                    │  reconnaissance detection
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│   Alert Manager    │  Creates structured JSON alerts
│                    │  Adds timestamps and severity
└─────────┬──────────┘
          │
          ▼
┌────────────────────┐
│   Incident         │  Generates forensic incident reports
│   Reporting        │  Security event documentation
└─────────┬──────────┘
          │
          ├────────────────────────────┐
          ▼                            ▼
┌────────────────────┐      ┌────────────────────┐
│   Alert Storage    │      │   Flask Dashboard  │
│   alerts.json      │      │   Live SOC UI      │
└────────────────────┘      └────────────────────┘
```

---

# Project Structure

```text
SentinelSOC/
│
├── logs/
│   ├── windows.log
│   ├── linux.log
│   └── kali.log
│
├── alerts/
│   └── alerts.json
│
├── reports/
│   └── incidents/
│
├── database/
│   └── soc.db
│
├── modules/
│   ├── collector.py
│   ├── detector.py
│   ├── alert_manager.py
│   ├── report_generator.py
│   └── mitre_mapper.py
│
├── dashboard/
│   ├── app.py
│   ├── templates/
│   └── static/
│
├── simulate_logs.py
├── main.py
├── requirements.txt
└── README.md
```

---

# Usage

## Generate Automatic Attack Logs

```bash
python simulate_logs.py
```

---

# Run Real-Time Monitoring

```bash
python main.py
```

---

# Launch Dashboard

```bash
cd dashboard
python app.py
```

---

# Example Alerts

```json
{
  "type": "Brute Force Attack",
  "severity": "High",
  "source": "windows.log",
  "ip": "192.168.1.50",
  "mitre": "T1110"
}
```

---

# MITRE ATT&CK Mapping

| MITRE ID | Technique |
|----------|------------|
| T1110 | Brute Force |
| T1068 | Privilege Escalation |
| T1046 | Network Service Scanning |

---

# Use Cases

### SOC Analysts
Monitor authentication abuse, reconnaissance activity, and privilege escalation attempts in real time.

### Blue Team / Defenders
Simulate attack scenarios and validate SIEM detection logic.

### Cybersecurity Students
Learn SOC workflows, incident response pipelines, and SIEM architecture.

### Security Researchers
Extend detection rules and integrate additional telemetry sources.

### Portfolio / Resume Project
Demonstrates practical cybersecurity engineering and SOC automation concepts.

---

# Tech Stack

| Layer | Technology |
|--------|-------------|
| Backend | Python |
| Dashboard | Flask |
| Detection Engine | Python + Regex |
| Visualization | HTML + CSS |
| Alert Storage | JSON |
| Incident Reporting | Python |
| Monitoring | Real-Time File Monitoring |
| Threat Mapping | MITRE ATT&CK |
| Attack Simulation | Custom Python Simulator |

---

# Future Enhancements

- SQLite database integration
- GeoIP attacker tracking
- Email alerting system
- Live dashboard auto-refresh
- AI-based anomaly detection
- Docker deployment
- Sigma/YARA rule support
- Threat intelligence API integration
- Splunk / ELK integration

---

# Resume Description

**SentinelSOC: Advanced SIEM-Based Log Monitoring and Threat Detection Platform**

- Developed a real-time SOC monitoring system using Python and Flask for automated threat detection and incident analysis.
- Implemented SIEM-style detection rules for brute-force attacks, privilege escalation, and reconnaissance activities.
- Built automated alert pipelines, MITRE ATT&CK mapping, incident reporting, and a live dashboard for security event visualization.
- Simulated multi-environment attack scenarios across Windows, Linux, and attacker systems for continuous monitoring workflows.

---

# License

MIT License
