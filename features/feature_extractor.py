import numpy as np
from scapy.layers.inet import IP, TCP, UDP


# ==========================================================
# Packet Feature Extraction
# ==========================================================

def extract_packet_features(packet):
    """
    Extract packet-level features from a Scapy packet.
    """

    if IP not in packet:
        return None

    features = {}

    # ------------------------------------------------------
    # IP Features
    # ------------------------------------------------------

    features["src_ip"] = packet[IP].src
    features["dst_ip"] = packet[IP].dst
    features["ttl"] = packet[IP].ttl
    features["packet_length"] = len(packet)
    features["protocol"] = packet[IP].proto

    # ------------------------------------------------------
    # TCP Features
    # ------------------------------------------------------

    if TCP in packet:
        features["src_port"] = packet[TCP].sport
        features["dst_port"] = packet[TCP].dport
        features["tcp_flags"] = int(packet[TCP].flags)
    else:
        features["src_port"] = 0
        features["dst_port"] = 0
        features["tcp_flags"] = 0

    # ------------------------------------------------------
    # UDP Features
    # ------------------------------------------------------

    if UDP in packet:
        features["udp_length"] = packet[UDP].len
    else:
        features["udp_length"] = 0

    return features


# ==========================================================
# Flow Feature Extraction
# ==========================================================

def extract_flow_features(flow):
    """
    Extract statistical flow-level features.

    These are calculated from the flow maintained by
    flow_manager.py and are used for live prediction.
    """

    duration = max(
        flow["last_seen"] - flow["start_time"],
        0.0001
    )

    packet_sizes = flow["packet_sizes"]
    inter_arrivals = flow["inter_arrival_times"]

    total_packets = flow["packet_count"]
    total_bytes = flow["total_bytes"]

    features = {

        # ==================================================
        # Flow Information
        # ==================================================

        "Flow Duration": duration,

        # ==================================================
        # Packet Statistics
        # ==================================================

        "Total Fwd Packets": total_packets,
        "Total Backward Packets": 0,

        "Total Length of Fwd Packets": total_bytes,
        "Total Length of Bwd Packets": 0,

        # ==================================================
        # Traffic Rate
        # ==================================================

        "Flow Bytes/s": total_bytes / duration,
        "Flow Packets/s": total_packets / duration,

        # ==================================================
        # Packet Size Statistics
        # ==================================================

        "Packet Length Mean": float(np.mean(packet_sizes)),
        "Packet Length Std": float(np.std(packet_sizes)),
        "Packet Length Variance": float(np.var(packet_sizes)),

        "Packet Length Max": float(np.max(packet_sizes)),
        "Packet Length Min": float(np.min(packet_sizes)),

        "Average Packet Size": float(np.mean(packet_sizes)),

        # ==================================================
        # Inter Arrival Time Statistics
        # ==================================================

        "Flow IAT Mean": float(np.mean(inter_arrivals)) if inter_arrivals else 0,
        "Flow IAT Std": float(np.std(inter_arrivals)) if inter_arrivals else 0,
        "Flow IAT Max": float(np.max(inter_arrivals)) if inter_arrivals else 0,
        "Flow IAT Min": float(np.min(inter_arrivals)) if inter_arrivals else 0,

        # ==================================================
        # Additional Useful Features
        # ==================================================

        "Total Bytes": total_bytes,
        "Total Packets": total_packets,

        "Min Packet Size": float(np.min(packet_sizes)),
        "Max Packet Size": float(np.max(packet_sizes)),

        "Mean Packet Size": float(np.mean(packet_sizes)),
        "Std Packet Size": float(np.std(packet_sizes))
    }

    return features