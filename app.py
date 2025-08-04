from flask import Flask, render_template, jsonify
import json
import os
from datetime import datetime
import threading
import time
import pytz
import random
import requests
import webbrowser

app = Flask(__name__)
latest_signal_path = "static/latest_signal.json"

def get_sa_time():
    return datetime.now(pytz.timezone("Africa/Johannesburg"))

def fetch_news_signal():
    sample_signals = [
        {"symbol": "XAUUSD", "action": "BUY", "source": "https://goldsite.com/news", "version": "1.4"},
        {"symbol": "GBPUSD", "action": "SELL", "source": "https://forexexample.com/news", "version": "1.4"},
        {"symbol": "EURUSD", "action": "BUY", "source": "https://eurinsight.com", "version": "1.4"},
        {"symbol": "BTCUSD", "action": "SELL", "source": "https://crypto.com/news", "version": "1.4"}
    ]
    return random.choice(sample_signals)

def signal_updater():
    while True:
        now = get_sa_time()
        if 10 <= now.hour <= 23:
            signal = fetch_news_signal()
            signal["timestamp"] = now.isoformat()
            with open(latest_signal_path, "w") as f:
                json.dump(signal, f, indent=2)
            print(f"Signal updated: {signal['symbol']} - {signal['action']}")
        else:
            print("Outside of trading window. Waiting...")
        time.sleep(1800)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/latest")
def latest():
    if os.path.exists(latest_signal_path):
        with open(latest_signal_path) as f:
            return jsonify(json.load(f))
    return jsonify({"message": "No signal yet"})

def launch_browser():
    webbrowser.open("http://localhost:5000")

if __name__ == "__main__":
    threading.Thread(target=signal_updater, daemon=True).start()
    threading.Timer(2, launch_browser).start()
    app.run(host="0.0.0.0", port=5000)
