# capture_packets.py
from scapy.all import sniff, wrpcap, get_if_list
from utils_config import load_config

cfg = load_config()
OUT = cfg["CAPTURE"]["output_pcap"]
IFACE = cfg["CAPTURE"]["iface"]
COUNT = int(cfg["CAPTURE"]["count"])
TIMEOUT = int(cfg["CAPTURE"]["timeout"])

def detect_loopback_iface():
    ifs = get_if_list()
    # common Windows loopback names: 'Loopback Pseudo-Interface 1', 'Npcap Loopback Adapter', 'lo'
    for name in ifs:
        if "Loopback" in name or name.lower().startswith("lo") or "npcap" in name.lower():
            return name
    # fallback to first iface
    return ifs[0] if ifs else None

def capture(output=OUT, iface=IFACE, count=COUNT, timeout=TIMEOUT):
    if iface is None:
        iface = detect_loopback_iface()
        print(f"[capture] auto-detected iface: {iface}")
    print(f"[capture] sniffing iface={iface} timeout={timeout}s count={count} ... (Press Ctrl+C to stop)")
    pkts = sniff(iface=iface, count=count if count>0 else 0, timeout=timeout)
    wrpcap(output, pkts)
    print(f"[capture] saved {len(pkts)} packets to {output}")

if __name__ == "__main__":
    capture()
