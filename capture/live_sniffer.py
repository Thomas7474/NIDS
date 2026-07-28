from scapy.all import sniff
from capture.packet_capture import process_packet

def start_sniffer():
    print("=" * 60)
    print("Live Packet Sniffer Started")
    print("=" * 60)

    sniff(
        prn=process_packet,
        store=False
    )