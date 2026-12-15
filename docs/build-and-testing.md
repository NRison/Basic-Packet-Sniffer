# Build and Testing Walkthrough

## 1. Create the project and virtual environment

```bash
mkdir packet-sniffer
cd packet-sniffer
python3 -m venv venv
source venv/bin/activate
```

A virtual environment keeps project dependencies separate from the system Python installation.

## 2. Install Scapy

```bash
pip install scapy
python -c "import scapy; print('Scapy installed successfully')"
```

Scapy 2.8.0 was installed successfully during this exercise. See `screenshots/01-setup-scapy-and-interface.webp`.

## 3. Identify the network interface

```bash
ip -br addr
```

The Kali VM showed `eth0` with IPv4 address `10.0.2.15`. The sniffer was configured to monitor `eth0`.

## 4. Build the packet handler

The `analyze_packet()` function:
1. Ignores packets without an IP layer.
2. Reads the source and destination IPv4 addresses.
3. Measures the packet length.
4. Checks for TCP, UDP, or ICMP layers.
5. Displays the protocol, addresses, ports, and size.

## 5. Start packet capture

```bash
sudo ./venv/bin/python sniffer.py
```

The Scapy `sniff()` function listens on `eth0`. The `prn` argument calls `analyze_packet()` for each captured packet. `store=False` avoids retaining every packet in Scapy's in-memory packet list.

## 6. Generate controlled test traffic

With the sniffer running in one terminal, use a second terminal:

### ICMP test

```bash
ping -c 4 8.8.8.8
```

The sniffer displayed ICMP packets in both directions.

### DNS / UDP test

```bash
nslookup example.com
```

The sniffer displayed UDP traffic involving port 53. The observed DNS resolver in the screenshot was `192.168.1.1`.

### HTTP / TCP test

```bash
curl http://example.com
```

The sniffer displayed TCP traffic to destination port 80 and the corresponding return traffic.

Stop the sniffer with `CTRL+C`.

## 7. Observed test outcome

All three protocol categories were observed:
- ICMP from the ping test.
- UDP during DNS lookup.
- TCP during the HTTP request.

These observations confirm that the basic packet handler classified the tested traffic. They do not imply that every possible packet type or network condition has been tested.
