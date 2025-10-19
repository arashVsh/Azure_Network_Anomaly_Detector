# label_features_simple.py
import pandas as pd
from utils_config import load_config

cfg = load_config()
IN = cfg["FEATURES"]["pcap_file"].replace(".pcap",".csv") if False else "traffic_features.csv"
OUT = cfg["LABEL"]["out_csv"]
ATT_START = float(cfg["LABEL"]["attack_start"])
ATT_END = float(cfg["LABEL"]["attack_end"])

def label_csv(features_csv="traffic_features.csv", out_csv=OUT, attack_windows=None):
    df = pd.read_csv(features_csv)
    df["label"] = 0
    if attack_windows:
        for (s,e) in attack_windows:
            df.loc[(df["time"] >= s) & (df["time"] <= e), "label"] = 1
    df.to_csv(out_csv, index=False)
    print(f"[label] wrote {out_csv} with labels. anomalous_count={df['label'].sum()} / {len(df)}")

if __name__ == "__main__":
    windows = []
    if ATT_END > ATT_START:
        windows.append((ATT_START, ATT_END))
        print(f"[label] Using attack window from config: {ATT_START} to {ATT_END}")
    else:
        print("[label] No attack window in config; all labels will be 0 (normal). Edit config.json to set attack_start and attack_end.")
    label_csv(features_csv="traffic_features.csv", out_csv=OUT, attack_windows=windows)
