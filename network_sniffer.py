from scapy.all import IP, TCP, UDP, wrpcap, rdpcap
packets = [
    IP(src="192.0.2.1", dst="192.0.2.2") / TCP(sport=5000, dport=80),
    IP(src="192.0.2.2", dst="192.0.2.1") / UDP(sport=6000, dport=53),
    IP(src="192.0.2.3", dst="192.0.2.4") / TCP(sport=4000, dport=443)
]
wrpcap("sample_capture.pcap", packets)

print("Network Sniffer Started")
print("Analyzing sample packets...")
captured_packets = rdpcap("sample_capture.pcap")
for packet in captured_packets:

    if IP in packet:

        source = packet[IP].src
        destination = packet[IP].dst

        if TCP in packet:
            protocol = "TCP"

        elif UDP in packet:
            protocol = "UDP"

        else:
            protocol = "Other"

        print("---------------------------")
        print("Source IP:", source)
        print("Destination IP:", destination)
        print("Protocol:", protocol)

print("---------------------------")
print("Packet analysis completed!")
