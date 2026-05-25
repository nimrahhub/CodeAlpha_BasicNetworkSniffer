# CodeAlpha_BasicNetworkSniffer

## 📋 Project Description

**CodeAlpha_BasicNetworkSniffer** is a beginner-friendly Python-based network packet sniffer built using the Scapy library. This tool captures and analyzes network packets in real-time, extracting crucial information such as source IP, destination IP, protocol type (TCP/UDP), port numbers, and payload data.

This project is designed for **educational purposes** to help users understand network protocols, packet structures, and how network communication works at the packet level.

---

## 🎯 What Does sniffer.py Do?

The `sniffer.py` script performs the following functions:

1. **Captures Network Packets**: Uses Scapy to sniff all incoming and outgoing network packets on your system.
2. **Extracts IP Information**: Identifies and displays source and destination IP addresses.
3. **Detects Protocols**: Recognizes whether packets use TCP, UDP, or other protocols.
4. **Shows Port Information**: Displays source and destination port numbers for TCP/UDP packets.
5. **Displays Payload Data**: Shows the raw data (payload) contained in each packet.
6. **Real-time Monitoring**: Displays packet information continuously until the program is stopped.

---

## 🛠️ Technologies Used

- **Python 3.6+** - Programming language
- **Scapy** - Powerful packet manipulation library
- **Kali Linux** - Recommended operating system for network analysis
- **TCP/IP Protocols** - Network communication protocols

---

## 📦 System Requirements

### Operating System
- **Kali Linux** (recommended for security testing)
- **Linux-based systems** (Ubuntu, Debian, etc.)
- **macOS** (with appropriate permissions)
- **Windows** (with Npcap or WinPcap installed)

### Hardware
- Minimum 2GB RAM
- Processor: Any modern CPU
- Network Interface Card (NIC)

### Privileges
- **Root or Administrator privileges** are required to capture packets
- On Linux: Use `sudo` command
- On Windows: Run as Administrator

### Python Version
- Python 3.6 or higher

---

## 📥 Installation Steps

### Step 1: Clone the Repository
```bash
git clone https://github.com/nimrahhub/CodeAlpha_BasicNetworkSniffer.git
cd CodeAlpha_BasicNetworkSniffer
```

### Step 2: Create Virtual Environment (Optional but Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Verify Scapy Installation
```bash
python3 -c "from scapy.all import IP; print('Scapy installed successfully!')"
```

---

## 🚀 How to Run the Project

### Basic Usage
```bash
sudo python3 sniffer.py
```

### On Kali Linux
```bash
sudo python3 sniffer.py
```

### On Windows (Run as Administrator)
```bash
python sniffer.py
```

### To Stop the Program
- Press **CTRL + C** to terminate the sniffer

---

## 📊 Example Output

```
Starting Packet Sniffer...
Press CTRL+C to stop.

==============================
Packet Captured at: 2024-05-25 14:32:45.123456
Source IP      : 192.168.1.100
Destination IP : 8.8.8.8
Protocol       : TCP
Source Port    : 54321
Destination Port: 443
Payload (raw data):
(Binary data displayed here)
==============================

==============================
Packet Captured at: 2024-05-25 14:32:46.654321
Source IP      : 192.168.1.100
Destination IP : 142.251.41.14
Protocol       : UDP
Source Port    : 53
Destination Port: 53
Payload (raw data):
(DNS query data)
==============================
```

---

## 📚 Learning Outcomes

After working with this project, you will understand:

### Network Concepts
- ✅ What are IP addresses and how they work
- ✅ Difference between TCP and UDP protocols
- ✅ What are ports and how they facilitate communication
- ✅ How network packets are structured
- ✅ The OSI model layers (especially Layer 3 and 4)

### Packet Structure
- ✅ IP header components (source, destination, TTL, flags)
- ✅ TCP header components (ports, flags, sequence numbers)
- ✅ UDP header components (ports, checksums)
- ✅ Payload data and its significance
- ✅ How data flows through network layers

### Security & Networking
- ✅ How packet sniffing works
- ✅ Importance of network security
- ✅ Basic network troubleshooting
- ✅ Understanding network traffic patterns
- ✅ Ethical considerations in network monitoring

---

## 🔧 Troubleshooting

### Issue: Permission Denied
**Solution**: Use `sudo` command to run with root privileges
```bash
sudo python3 sniffer.py
```

### Issue: Scapy Not Found
**Solution**: Reinstall Scapy
```bash
pip install --upgrade scapy
```

### Issue: No Packets Captured
**Possible Causes**:
- Network interface is not active
- Firewall is blocking packet capture
- Application doesn't have permission to capture packets

**Solutions**:
- Ensure you're connected to a network
- Disable firewall temporarily for testing
- Run with `sudo` privileges

### Issue: On Windows - Npcap Not Installed
**Solution**: Download and install Npcap from https://npcap.com/

---

## ⚖️ Legal and Ethical Considerations

### Important Notice
- **Only use this tool on networks you own or have explicit permission to monitor**
- Packet sniffing on other people's networks without consent is **illegal**
- This tool is designed for **educational and authorized testing purposes only**
- Always obtain proper authorization before performing any network analysis
- Respect privacy and network security regulations

---

## 📖 Next Steps for Learning

1. **Experiment with filtering**: Modify the code to capture only specific protocols
2. **Add more features**: Save packets to a file (PCAP format)
3. **Analyze traffic patterns**: Study different types of network traffic
4. **Advanced filtering**: Use BPF (Berkeley Packet Filter) syntax
5. **GUI Development**: Create a graphical interface for the sniffer

---

## 📞 Support

For issues, questions, or improvements:
- Open an issue on GitHub
- Check Scapy documentation: https://scapy.readthedocs.io/

---

## 📄 License

This project is open-source and available for educational purposes.

---

**Happy Learning! 🎓**

Created with ❤️ for network enthusiasts and aspiring cybersecurity professionals.