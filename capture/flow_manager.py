import time

flows = {}


def get_flow_key(src, dst, sport, dport, protocol):
    """
    Create a bidirectional flow key.

    A→B and B→A belong to the same flow.
    """

    forward = (src, sport)
    backward = (dst, dport)

    if forward <= backward:
        return (
            src,
            dst,
            sport,
            dport,
            protocol
        )

    return (
        dst,
        src,
        dport,
        sport,
        protocol
    )


def update_flow(
    src,
    dst,
    sport,
    dport,
    protocol,
    packet_length,
    tcp_flags=0,
    ttl=0,
    window=0,
    header_length=20
):

    now = time.time()

    key = get_flow_key(
        src,
        dst,
        sport,
        dport,
        protocol
    )

    if key not in flows:

        flows[key] = {

            ##################################################
            # Time
            ##################################################

            "start_time": now,
            "last_seen": now,

            ##################################################
            # Direction
            ##################################################

            "forward_src": src,
            "forward_dst": dst,

            ##################################################
            # Counters
            ##################################################

            "packet_count": 0,
            "total_bytes": 0,

            "fwd_packets": 0,
            "bwd_packets": 0,

            "fwd_bytes": 0,
            "bwd_bytes": 0,

            ##################################################
            # Packet Sizes
            ##################################################

            "packet_sizes": [],
            "fwd_packet_sizes": [],
            "bwd_packet_sizes": [],

            ##################################################
            # Inter Arrival Times
            ##################################################

            "inter_arrival_times": [],
            "fwd_iat": [],
            "bwd_iat": [],

            "last_packet_time": now,
            "last_fwd_time": now,
            "last_bwd_time": now,

            ##################################################
            # TCP Flags
            ##################################################

            "FIN": 0,
            "SYN": 0,
            "RST": 0,
            "PSH": 0,
            "ACK": 0,
            "URG": 0,
            "ECE": 0,
            "CWE": 0,

            ##################################################
            # Header Length
            ##################################################

            "fwd_header_length": 0,
            "bwd_header_length": 0,

            ##################################################
            # Window Sizes
            ##################################################

            "init_win_fwd": window,
            "init_win_bwd": 0,

            ##################################################
            # Active / Idle
            ##################################################

            "active_times": [],
            "idle_times": [],

            "active_start": now,

            ##################################################
            # TTL
            ##################################################

            "ttl_values": [],

            ##################################################
            # Misc
            ##################################################

            "destination_port": dport
        }

    flow = flows[key]

    ##################################################
    # Time
    ##################################################

    gap = now - flow["last_packet_time"]

    flow["inter_arrival_times"].append(gap)

    flow["last_packet_time"] = now

    ##################################################
    # Active / Idle
    ##################################################

    if gap > 1:

        active = flow["last_seen"] - flow["active_start"]

        flow["active_times"].append(active)

        flow["idle_times"].append(gap)

        flow["active_start"] = now

    flow["last_seen"] = now

    ##################################################
    # Packet Counters
    ##################################################

    flow["packet_count"] += 1

    flow["total_bytes"] += packet_length

    flow["packet_sizes"].append(packet_length)

    ##################################################
    # Forward / Backward
    ##################################################

    if src == flow["forward_src"]:

        flow["fwd_packets"] += 1

        flow["fwd_bytes"] += packet_length

        flow["fwd_packet_sizes"].append(packet_length)

        flow["fwd_iat"].append(
            now - flow["last_fwd_time"]
        )

        flow["last_fwd_time"] = now

        flow["fwd_header_length"] += header_length

    else:

        flow["bwd_packets"] += 1

        flow["bwd_bytes"] += packet_length

        flow["bwd_packet_sizes"].append(packet_length)

        flow["bwd_iat"].append(
            now - flow["last_bwd_time"]
        )

        flow["last_bwd_time"] = now

        flow["bwd_header_length"] += header_length

    ##################################################
    # TTL
    ##################################################

    flow["ttl_values"].append(ttl)

    ##################################################
    # TCP Flags
    ##################################################

    if tcp_flags & 0x01:
        flow["FIN"] += 1

    if tcp_flags & 0x02:
        flow["SYN"] += 1

    if tcp_flags & 0x04:
        flow["RST"] += 1

    if tcp_flags & 0x08:
        flow["PSH"] += 1

    if tcp_flags & 0x10:
        flow["ACK"] += 1

    if tcp_flags & 0x20:
        flow["URG"] += 1

    if tcp_flags & 0x40:
        flow["ECE"] += 1

    if tcp_flags & 0x80:
        flow["CWE"] += 1

    return flow