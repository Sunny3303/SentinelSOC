from flask import Flask, render_template
import json
import os

app = Flask(__name__)

ALERT_FILE = "../alerts/alerts.json"

@app.route("/")
def home():

    alerts = []

    # Check if alert file exists
    if os.path.exists(ALERT_FILE):

        with open(ALERT_FILE, "r") as file:

            for line in file:

                try:
                    alerts.append(json.loads(line))

                except:
                    pass

    # Show newest alerts first
    alerts.reverse()

    return render_template("index.html", alerts=alerts)

if __name__ == "__main__":

    app.run(debug=True)