# train_detector.py
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from dataset_loader import load_nsl_kdd

print("[train] loading dataset...")
X_train, X_test, y_train, y_test = load_nsl_kdd()

print("[train] training RandomForest...")
clf = RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1)
clf.fit(X_train, y_train)

print("[train] evaluating on test split...")
y_pred = clf.predict(X_test)
print("\n[train] Classification Report:\n", classification_report(y_test, y_pred, digits=3))
print("[train] Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

joblib.dump(clf, "network_detector.pkl")
print("[train] saved model -> network_detector.pkl")
