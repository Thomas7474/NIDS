from scapy.all import rdpcap
from capture.packet_capture import process_packet
from capture.flow_manager import flows


def analyze_pcap(path):

    # Clear previous flows before analyzing uploaded PCAP
    flows.clear()

    packets = rdpcap(path)

    print("=" * 60)
    print(f"Loaded {len(packets)} packets")
    print("=" * 60)

    MAX_PACKETS = min(len(packets), 500)

    for packet in packets[:MAX_PACKETS]:
        process_packet(packet)

    print(f"Analysis completed. Processed {MAX_PACKETS} packets.")