# infer_local.py
import joblib
import pandas as pd
import numpy as np
from dataset_loader import load_nsl_kdd
from sklearn.metrics import classification_report

print("[infer] loading model...")
clf = joblib.load("network_detector.pkl")

_, X_test, _, y_test = load_nsl_kdd()

print("[infer] making predictions on test set...")
y_pred = clf.predict(X_test)

report = classification_report(y_test, y_pred, digits=3)
print("\n[infer] Report:\n", report)

# Simulate one sample query (as if Azure Function called it)
sample = X_test.iloc[0].to_dict()
pred = clf.predict(np.array(list(sample.values())).reshape(1, -1))[0]
print(f"[infer] sample prediction: {'attack' if pred == 1 else 'normal'}")

# Save predictions to CSV for inspection
pd.DataFrame({"y_true": y_test, "y_pred": y_pred}).to_csv("predictions.csv", index=False)
print("[infer] wrote predictions.csv")
