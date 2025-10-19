# infer_local.py
import pandas as pd
import joblib
import numpy as np
from utils_config import load_config

cfg = load_config()
MODEL = cfg["MODEL"]["model_file"]
IN = cfg["FEATURES"]["out_csv"]
OUT = "predictions.csv"

def infer(model_file=MODEL, features_csv=IN, out=OUT):
    clf = joblib.load(model_file)
    df = pd.read_csv(features_csv)
    X = df[["pkt_len","proto","ttl","sport","dport","udp_sport","udp_dport","iat"]].fillna(0).astype(float)
    preds = clf.predict(X)
    df["pred_outlier"] = np.where(preds == -1, 1, 0)
    df.to_csv(out, index=False)
    print(f"[infer] wrote {out}. anomalous_count={df['pred_outlier'].sum()}")

if __name__ == "__main__":
    infer()
