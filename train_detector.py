# train_detector.py
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import joblib
from utils_config import load_config

cfg = load_config()
IN = cfg["LABEL"]["out_csv"]
OUT = cfg["MODEL"]["model_file"]

def train(features_csv=IN, model_out=OUT):
    df = pd.read_csv(features_csv)
    X = df[["pkt_len","proto","ttl","sport","dport","udp_sport","udp_dport","iat"]].fillna(0).astype(float)
    clf = IsolationForest(n_estimators=200, contamination=0.1, random_state=42)
    clf.fit(X)
    joblib.dump(clf, model_out)
    print(f"[train] saved model to {model_out}")
    if "label" in df.columns:
        y = df["label"].values
        preds = clf.predict(X)
        preds_bin = np.where(preds == -1, 1, 0)
        from sklearn.metrics import classification_report
        print("[train] evaluation vs provided labels:")
        print(classification_report(y, preds_bin, digits=3))
    return clf

if __name__ == "__main__":
    train()
