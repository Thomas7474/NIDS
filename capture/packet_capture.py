import os

from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP

from capture.flow_manager import update_flow
from database.crud import save_prediction

from flask import Flask
from config import Config
from database import db

from features.feature_extractor import (
    extract_packet_features,
    extract_flow_features
)

# ==========================================================
# Flask Setup
# ==========================================================

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
app.app_context().push()

# ==========================================================
# Packet Processing
# ==========================================================

def process_packet(packet):

    if IP not in packet:
        return

    print("\n================================================")
    print("PACKET RECEIVED")
    print(packet[IP].src, "->", packet[IP].dst)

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


    print("Protocol:", protocol)

    # ======================================================
    # Feature Extraction
    # ======================================================

    extract_packet_features(packet)

    tcp_flags = 0
    window = 0

    if TCP in packet:
        tcp_flags = int(packet[TCP].flags)
        window = packet[TCP].window

    flow = update_flow(
        src=packet[IP].src,
        dst=packet[IP].dst,
        sport=sport,
        dport=dport,
        protocol=protocol,
        packet_length=len(packet),
        tcp_flags=tcp_flags,
        ttl=packet[IP].ttl,
        window=window,
        header_length=packet[IP].ihl * 4
    )

    flow_features = extract_flow_features(flow)

    print("Flow Packet Count :", flow["packet_count"])

    # ======================================================
    # TEMPORARY TEST
    # ======================================================

    label = "SSH Brute Force"
    confidence = 0.99

    print("FORCING LABEL :", label)

    save_prediction(
        source_ip=packet[IP].src,
        destination_ip=packet[IP].dst,
        protocol=protocol,
        packet_count=flow["packet_count"],
        total_bytes=flow["total_bytes"],
        prediction=label,
        confidence=confidence
    )

    print("Saved to MySQL")

# ==========================================================
# Standalone Sniffer
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("Packet Capture Started")
    print("=" * 60)

    sniff(
        prn=process_packet,
        store=False
    )