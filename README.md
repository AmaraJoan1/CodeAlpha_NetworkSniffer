A basic network packet sniffer built in Python with Scapy, created for the CodeAlpha Cyber Security Internship (Task 1).

## What it does
- Captures live network packets
- Shows source IP, destination IP and protocol (TCP/UDP)
- Displays the start of each packet's payload

## Requirements
- Python 3
- Scapy: python -m pip install scapy
- Npcap (Windows): https://npcap.com

## How to run
Open Command Prompt as Administrator, then:

    python sniffer.py

## Notes
- Readable payloads (e.g. HTTP) are unencrypted traffic. Gibberish payloads are encrypted HTTPS/TLS traffic.
- For learning use only, on networks you own or have permission to monitor.
