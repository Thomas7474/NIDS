import time

# ==========================================================
# Active Flows Dictionary
# ==========================================================

flows = {}


def update_flow(src, dst, sport, dport, protocol, packet_length):
    """
    Updates statistics for every packet belonging to a flow.

    A flow is identified by:
        Source IP
        Destination IP
        Source Port
        Destination Port
        Protocol
    """

    key = (
        src,
        dst,
        sport,
        dport,
        protocol
    )

    current_time = time.time()

    # ======================================================
    # New Flow
    # ======================================================

    if key not in flows:

        flows[key] = {

            # Flow Identification
            "src": src,
            "dst": dst,
            "sport": sport,
            "dport": dport,
            "protocol": protocol,

            # Time Statistics
            "start_time": current_time,
            "last_seen": current_time,

            # Packet Statistics
            "packet_count": 1,
            "forward_packets": 1,
            "backward_packets": 0,

            # Byte Statistics
            "total_bytes": packet_length,
            "forward_bytes": packet_length,
            "backward_bytes": 0,

            # Packet Length Statistics
            "packet_sizes": [packet_length],

            # Timing
            "timestamps": [current_time],
            "inter_arrival_times": [],

            # TCP Flags
            "tcp_flags": [],

            # Flow State
            "flow_duration": 0

        }

        return flows[key]

    # ======================================================
    # Existing Flow
    # ======================================================

    flow = flows[key]

    # ------------------------------
    # Update timing
    # ------------------------------

    inter_arrival = current_time - flow["last_seen"]

    flow["inter_arrival_times"].append(inter_arrival)

    flow["last_seen"] = current_time

    flow["timestamps"].append(current_time)

    flow["flow_duration"] = (
        current_time - flow["start_time"]
    )

    # ------------------------------
    # Update packet counts
    # ------------------------------

    flow["packet_count"] += 1

    flow["forward_packets"] += 1

    # ------------------------------
    # Update byte counts
    # ------------------------------

    flow["total_bytes"] += packet_length

    flow["forward_bytes"] += packet_length

    # ------------------------------
    # Packet Length Statistics
    # ------------------------------

    flow["packet_sizes"].append(packet_length)

    return flow


# ==========================================================
# Retrieve Flow
# ==========================================================

def get_flow(key):
    """
    Returns a flow if it exists.
    """

    return flows.get(key)


# ==========================================================
# Remove Flow
# ==========================================================

def remove_flow(key):
    """
    Removes completed flow from memory.
    """

    if key in flows:
        del flows[key]


# ==========================================================
# Get All Active Flows
# ==========================================================

def get_all_flows():
    """
    Returns every active flow.
    """

    return flows