from scapy.all import sniff, IP, TCP, UDP, Raw
from datetime import datetime

# Function to process each packet
def process_packet(packet):
    print("\n==============================")
    print("Packet Captured at:", datetime.now())

    # Check if IP layer exists
    if packet.haslayer(IP):
        ip_layer = packet[IP]
        print(f"Source IP      : {ip_layer.src}")
        print(f"Destination IP : {ip_layer.dst}")

        # Detect protocol
        if packet.haslayer(TCP):
            print("Protocol       : TCP")
            tcp_layer = packet[TCP]
            print(f"Source Port    : {tcp_layer.sport}")
            print(f"Destination Port: {tcp_layer.dport}")

        elif packet.haslayer(UDP):
            print("Protocol       : UDP")
            udp_layer = packet[UDP]
            print(f"Source Port    : {udp_layer.sport}")
            print(f"Destination Port: {udp_layer.dport}")

        else:
            print("Protocol       : Other")

        # Show payload (data)
        if packet.haslayer(Raw):
            print("Payload (raw data):")
            try:
                print(packet[Raw].load.decode(errors="ignore"))
            except:
                print(packet[Raw].load)

    else:
        print("Non-IP Packet")

    print("==============================")

# Main function
def main():
    print("Starting Packet Sniffer...")
    print("Press CTRL+C to stop.\n")

    # Start sniffing (0 = infinite)
    sniff(prn=process_packet, store=False)

# Run program
if __name__ == "__main__":
    main()