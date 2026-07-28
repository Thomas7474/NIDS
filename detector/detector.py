from scapy.layers.inet import IP, TCP, UDP

from capture.flow_manager import update_flow
from features.feature_extractor import extract_flow_features
from prediction import predict_attack
from database.crud import save_prediction


def detect(packet):
    """
    Complete detection pipeline.
    """

    if IP not in packet:
        return None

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

    # ----------------------------------------
    # Update Flow
    # ----------------------------------------

    flow = update_flow(
        packet[IP].src,
        packet[IP].dst,
        sport,
        dport,
        protocol,
        len(packet)
    )

    # Wait until enough packets exist
    if flow["packet_count"] < 5:
        return None

    # ----------------------------------------
    # Extract Flow Features
    # ----------------------------------------

    flow_features = extract_flow_features(flow)

    # ----------------------------------------
    # AI Prediction
    # ----------------------------------------

    label, confidence = predict_attack(flow_features)

    # ----------------------------------------
    # Save Prediction
    # ----------------------------------------

    save_prediction(
        source_ip=packet[IP].src,
        destination_ip=packet[IP].dst,
        protocol=protocol,
        packet_count=flow["packet_count"],
        total_bytes=flow["total_bytes"],
        prediction=label,
        confidence=confidence
    )

    return {
        "label": label,
        "confidence": confidence,
        "flow": flow,
        "features": flow_features
    }