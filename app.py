import os

from flask import Flask
from flask import render_template
from flask import jsonify
from flask import request
from flask import redirect

from config import Config

from database import db
from database.models import PacketLog

from capture.pcap_reader import analyze_pcap

from threading import Thread
from capture.live_sniffer import start_sniffer

app = Flask(__name__)

# ==========================================================
# Configuration
# ==========================================================

app.config.from_object(Config)

UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

db.init_app(app)

# ==========================================================
# Create Database Tables
# ==========================================================

with app.app_context():
    db.create_all()

sniffer_thread = Thread(
    target=start_sniffer,
    daemon=True
)

import os

if os.environ.get("WERKZEUG_RUN_MAIN") == "true" or not app.debug:
    sniffer_thread = Thread(
        target=start_sniffer,
        daemon=True
    )
    sniffer_thread.start()

# ==========================================================
# Home Page
# ==========================================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================================
# Upload Page
# ==========================================================

@app.route("/upload")
def upload():

    return render_template("upload.html")


# ==========================================================
# Analyze Uploaded PCAP
# ==========================================================

@app.route("/analyze", methods=["POST"])
def analyze():

    if "pcap_file" not in request.files:
        return "No file uploaded."

    file = request.files["pcap_file"]

    if file.filename == "":
        return "Please choose a PCAP file."

    save_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(save_path)

    print(f"\nUploaded File : {save_path}")

    analyze_pcap(save_path)

    return redirect("/")


# ==========================================================
# Dashboard API
# ==========================================================

@app.route("/api/dashboard")
def dashboard():

    logs = PacketLog.query.order_by(
        PacketLog.timestamp.desc()
    ).limit(50).all()

    data = []

    for log in logs:

        data.append({

            "timestamp": log.timestamp.strftime("%Y-%m-%d %H:%M:%S"),

            "source_ip": log.source_ip,

            "destination_ip": log.destination_ip,

            "protocol": log.protocol,

            "packet_count": log.packet_count,

            "total_bytes": log.total_bytes,

            "prediction": log.prediction,

            "confidence": round(log.confidence * 100, 2)

        })

    total_packets = PacketLog.query.count()

    attack_packets = PacketLog.query.filter(
        PacketLog.prediction != "BENIGN"
    ).count()

    benign_packets = PacketLog.query.filter(
        PacketLog.prediction == "BENIGN"
    ).count()

    print("Total Packets :", total_packets)
    print("Attack Packets:", attack_packets)
    print("Benign Packets:", benign_packets)

    return jsonify({

        "total_packets": total_packets,

        "attack_packets": attack_packets,

        "benign_packets": benign_packets,

        "logs": data

    })


# ==========================================================
# Run Flask
# ==========================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )