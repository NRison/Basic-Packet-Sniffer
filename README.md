# Basic Python Packet Sniffer

A beginner cybersecurity project that builds a simple live packet sniffer in Python using Scapy on Kali Linux.

The program captures IP packets on the `eth0` interface and displays:
- Protocol classification (TCP, UDP, ICMP, or OTHER)
- Source IP address
- Destination IP address
- Source and destination ports for TCP/UDP
- Packet size in bytes

This repository documents the initial build, testing, debugging mistakes, and corrections. It intentionally represents the **basic terminal-output version** of the sniffer. CSV logging and additional reporting are not included; they are reserved for a separate future project.

## Environment

- Operating system: Kali Linux running in Oracle VirtualBox
- Python: Python 3 (the exact version was not recorded)
- Scapy: 2.8.0
- Virtual environment: `venv`
- Network interface used: `eth0`
- Kali IPv4 address shown: `10.0.2.15`

## Project structure

```text
packet-sniffer-basic/
├── README.md
├── .gitignore
├── requirements.txt
├── sniffer.py
├── docs/
│   ├── build-and-testing.md
│   └── troubleshooting.md
└── screenshots/
    ├── 01-setup-scapy-and-interface.webp
    ├── 02-initial-syntax-error.webp
    ├── 03-first-successful-udp-capture.webp
    ├── 04-initial-sniffer-code.webp
    ├── 05-source-variable-warning.webp
    ├── 06-indentation-problem-in-code.webp
    ├── 07-function-code-review.webp
    ├── 08-generated-test-traffic.webp
    ├── 09-sniffer-running-and-udp.webp
    ├── 10-icmp-capture.webp
    ├── 11-udp-and-tcp-captures.webp
    └── 12-final-analyze-packet-function.webp
```

## Setup

```bash
mkdir packet-sniffer
cd packet-sniffer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Confirm Scapy is installed:

```bash
python -c "import scapy; print('Scapy installed successfully')"
```

Check the available interface and IP address:

```bash
ip -br addr
```

The interface used during this exercise was `eth0`. If your interface has a different name, update the `iface` value in `sniffer.py`.

## Run

Packet capture generally requires elevated privileges:

```bash
sudo ./venv/bin/python sniffer.py
```

Stop the capture with `CTRL+C`.

Only capture traffic on systems and networks you own or are explicitly authorized to monitor. This project was tested using traffic generated from the Kali VM itself.

## Testing performed

The sniffer was tested by generating traffic from a second terminal:

```bash
ping -c 4 8.8.8.8
nslookup example.com
curl http://example.com
```

Observed results included:
- ICMP packets to and from `8.8.8.8`
- UDP DNS traffic involving port 53
- TCP traffic to destination port 80 during the HTTP request

The screenshots preserve the terminal output from these tests. Network addresses and packet sizes are observations from this particular run and may differ on another system.

## What I learned

- How to create and activate a Python virtual environment.
- How to install and import Scapy.
- How to identify a network interface.
- How to capture packets with Scapy's `sniff()` function.
- How to inspect IP, TCP, UDP, and ICMP layers.
- How to extract source/destination IP addresses and ports.
- How Python indentation and string syntax affect program execution.
- How to use controlled ping, DNS, and HTTP requests to test packet classification.

## Scope and limitations

This is a learning project, not a production network-monitoring tool. It:
- Captures only packets visible on the selected interface.
- Processes IPv4 packets with an IP layer.
- Does not reconstruct TCP streams or deeply inspect application payloads.
- Does not save results to CSV or a database.
- Does not include a graphical interface or protocol statistics dashboard.

## Next project

A separate follow-on project can extend the idea with persistent packet logging, timestamps, CSV export, and summary reporting. Those features are deliberately outside the scope of this repository.
