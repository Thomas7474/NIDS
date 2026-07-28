from scapy.all import rdpcap, sendp, get_if_list

pcap_file = "uploads/hydra_ssh2.pcap"

packets = rdpcap(pcap_file)

print("Packets loaded:", len(packets))

print("Available interfaces:")
print(get_if_list())

sendp(
    packets,
    iface="Wi-Fi",
    inter=0.01
)

print("Replay completed")