from scapy.all import sniff, IP, TCP, UDP, Raw

def show(packet):
    if IP in packet:
        proto = "TCP" if TCP in packet else "UDP" if UDP in packet else "Other"
        print(packet[IP].src, "->", packet[IP].dst, "|", proto)
        if Raw in packet:
            print("Payload:", bytes(packet[Raw].load)[:50])

sniff(prn=show, count=20)