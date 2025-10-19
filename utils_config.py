# utils_config.py
import json, os

DEFAULTS = {
    "HOST": "127.0.0.1",
    "PORT": 8080,
    "NORMAL": {"n_requests": 200, "pause": 0.1},
    "ATTACK": {"method": "scapy_syn", "count": 1000, "burst_delay": 0.0},
    "CAPTURE": {"output_pcap": "traffic.pcap", "iface": None, "count": 0, "timeout": 30},
    "FEATURES": {"pcap_file": "traffic.pcap", "out_csv": "traffic_features.csv"},
    "LABEL": {"out_csv": "traffic_features_labeled.csv", "attack_start": 0.0, "attack_end": 0.0},
    "MODEL": {"model_file": "network_detector.pkl"}
}

def load_config(path="config.json"):
    cfg = DEFAULTS.copy()
    if os.path.exists(path):
        try:
            user = json.load(open(path, "r"))
            # shallow merge for top-level keys
            for k,v in user.items():
                if isinstance(v, dict) and k in cfg:
                    cfg[k].update(v)
                else:
                    cfg[k] = v
        except Exception as e:
            print(f"[config] failed to read {path}: {e}. Using defaults.")
    return cfg
