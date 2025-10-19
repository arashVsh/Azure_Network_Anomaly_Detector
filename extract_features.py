# extract_features.py
from scapy.all import rdpcap, IP, TCP, UDP
import pandas as pd
from utils_config import load_config

cfg = load_config()
PCAP = cfg["FEATURES"]["pcap_file"]
OUT = cfg["FEATURES"]["out_csv"]

def extract(pcap=PCAP, out_csv=OUT):
    pkts = rdpcap(pcap)
    rows = []
    for p in pkts:
        try:
            row = {}
            row["time"] = float(p.time)
            row["pkt_len"] = len(p)
            if IP in p:
                row["src"] = p[IP].src
                row["dst"] = p[IP].dst
                row["proto"] = int(p[IP].proto)
                row["ttl"] = int(p[IP].ttl)
            else:
                row["src"] = None; row["dst"] = None; row["proto"] = -1; row["ttl"] = -1
            if TCP in p:
                row["sport"] = int(p[TCP].sport); row["dport"] = int(p[TCP].dport); row["tcp_flags"] = str(p[TCP].flags)
            else:
                row["sport"] = -1; row["dport"] = -1; row["tcp_flags"] = ""
            if UDP in p:
                row["udp_sport"] = int(p[UDP].sport); row["udp_dport"] = int(p[UDP].dport)
            else:
                row["udp_sport"] = -1; row["udp_dport"] = -1
            rows.append(row)
        except Exception:
            continue
    df = pd.DataFrame(rows)
    df = df.sort_values("time").reset_index(drop=True)
    df["iat"] = df["time"].diff().fillna(0.0)
    df.to_csv(out_csv, index=False)
    print(f"[extract] wrote {len(df)} rows to {out_csv}")

if __name__ == "__main__":
    extract()
