import csv
import os
from datetime import datetime

from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP

from capture.flow_manager import update_flow

from database.crud import save_packet

from prediction import predict_attack

# Correct import from features folder
from features.feature_extractor import (
    extract_packet_features,
    extract_flow_features
)

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "packets.csv")

# ==========================================================
# Create CSV if it doesn't exist
# ==========================================================

if not os.path.exists(LOG_FILE):

    with open(LOG_FILE, "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            "timestamp",
            "source_ip",
            "destination_ip",
            "protocol",
            "source_port",
            "destination_port",
            "packet_length"
        ])

# ==========================================================
# Packet Processing
# ==========================================================

def process_packet(packet):

    if IP not in packet:
        return

    protocol = "OTHER"
    sport = 0
    dport = 0

    if TCP in packet:

        protocol = "TCP"
        sport = packet[TCP].sport
        dport = packet[TCP].dport

    elif UDP in packet:

        protocol = "UDP"
        sport = packet[UDP].sport
        dport = packet[UDP].dport

    # ------------------------------------------------------
    # Save Packet
    # ------------------------------------------------------

    with open(LOG_FILE, "a", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            datetime.now(),
            packet[IP].src,
            packet[IP].dst,
            protocol,
            sport,
            dport,
            len(packet)
        ])

    # ------------------------------------------------------
    # Packet Features
    # ------------------------------------------------------

    packet_features = extract_packet_features(packet)

    # ------------------------------------------------------
    # Flow Update
    # ------------------------------------------------------

    flow = update_flow(
        packet[IP].src,
        packet[IP].dst,
        sport,
        dport,
        protocol,
        len(packet)
    )


    flow_features = extract_flow_features(flow)

    label, confidence = predict_attack(flow_features)

    # Save into MySQL
    save_packet(
    source_ip=packet[IP].src,
    destination_ip=packet[IP].dst,
    protocol=protocol,
    prediction=label
)
    # ------------------------------------------------------
# AI Prediction
# ------------------------------------------------------

    if flow["packet_count"] >= 5:

        try:

            label, confidence = predict_attack(flow_features)

            print("\nAI Prediction")
            print("------------------------------")
            print(f"Attack Type : {label}")
            print(f"Confidence  : {confidence * 100:.2f}%")

        except Exception as e:

            print("Prediction Error:", e)

    # ------------------------------------------------------
    # Flow Features
    # ------------------------------------------------------

    flow_features = extract_flow_features(flow)

    # ------------------------------------------------------
    # Console Output
    # ------------------------------------------------------

    print("\n" + "=" * 60)
    print(f"{protocol} Packet")
    print("=" * 60)

    print(f"Source      : {packet[IP].src}")
    print(f"Destination : {packet[IP].dst}")
    print(f"Length      : {len(packet)} bytes")

    print("\nFlow Statistics")
    print("------------------------------")
    print(f"Packets      : {flow['packet_count']}")
    print(f"Bytes        : {flow['total_bytes']}")
    print(f"Duration     : {flow_features['Flow Duration']:.4f} sec")
    print(f"Bytes/sec    : {flow_features['Flow Bytes/s']:.2f}")
    print(f"Packets/sec  : {flow_features['Flow Packets/s']:.2f}")

# ==========================================================
# Start Sniffing
# ==========================================================

print("=" * 60)
print("Real-Time Packet Capture Started...")
print("=" * 60)

sniff(
    prn=process_packet,
    store=False
)