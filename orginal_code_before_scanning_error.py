from scapy.all import sniff, IP, TCP, UDP, ICMP

def analyze_packet(packet):

    # Make sure the packet contains an IP layer
    if IP in packet:

        source = packet[IP].src
        destination = packet[IP].dst
        size = len(packet)

        # Identify the protocol
        if TCP in packet:
            protocol = "TCP"
            ports = f"{packet[TCP].sport} -> {packet[TCP].dport}"

        elif UDP in packet:
            protocol = "UDP"
            ports = f"{packet[UDP].sport} -> {packet[UDP].dport}"

        elif ICMP in packet:
            protocol = "ICMP"
            ports = "N/A"

        else:
            protocol = "OTHER"
            ports = "N/A"

        print("--------------------------------")
        print(f"Protocol: {protocol}")
        print(f"Source IP: {source}")
        print(f"Destination IP: {destination}")
        print(f"Ports: {ports}")
        print(f"Packet Size: {size} bytes")


print("Starting Python Packet Sniffer...")
print("Monitoring interface: eth0")
print("Press CTRL+C to stop.")

sniff(
    iface="eth0",
    prn=analyze_packet,
    store=False
)
