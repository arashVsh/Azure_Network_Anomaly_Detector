# dataset_loader.py
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

def load_nsl_kdd():
    """
    Robust loader for NSL-KDD KDDTrain+.txt (handles comma-separated format
    and the extra trailing 'difficulty' column).
    Returns: X_train, X_test, y_train, y_test
    """
    url = "https://raw.githubusercontent.com/defcom17/NSL_KDD/master/KDDTrain+.txt"

    # define expected columns (note: we include 'difficulty' as the final extra column)
    col_names = [
        "duration","protocol_type","service","flag","src_bytes","dst_bytes",
        "land","wrong_fragment","urgent","hot","num_failed_logins","logged_in",
        "num_compromised","root_shell","su_attempted","num_root","num_file_creations",
        "num_shells","num_access_files","num_outbound_cmds","is_host_login","is_guest_login",
        "count","srv_count","serror_rate","srv_serror_rate","rerror_rate","srv_rerror_rate",
        "same_srv_rate","diff_srv_rate","srv_diff_host_rate","dst_host_count","dst_host_srv_count",
        "dst_host_same_srv_rate","dst_host_diff_srv_rate","dst_host_same_src_port_rate",
        "dst_host_srv_diff_host_rate","dst_host_serror_rate","dst_host_srv_serror_rate",
        "dst_host_rerror_rate","dst_host_srv_rerror_rate","label","difficulty"
    ]

    print("[dataset] attempting to download NSL-KDD and parse as comma-separated...")
    # Try comma-separated first (this is the usual format)
    try:
        df = pd.read_csv(url, names=col_names, sep=",", engine="python", header=None)
        print(f"[dataset] read with sep=',' shape={df.shape}")
    except Exception as e:
        print("[dataset] failed to read with comma sep:", e)
        print("[dataset] trying whitespace-separated fallback...")
        df = pd.read_csv(url, names=col_names, sep=r"\s+", engine="python", header=None)
        print(f"[dataset] read with sep='\\s+' shape={df.shape}")

    # If we somehow still don't have the expected number of columns, raise useful error
    if df.shape[1] != len(col_names):
        raise ValueError(f"[dataset] Column mismatch: expected {len(col_names)} columns, got {df.shape[1]}. "
                         f"First row sample: {df.iloc[0].tolist()[:5]} ...")

    # Drop the 'difficulty' column (not used for training)
    if "difficulty" in df.columns:
        df = df.drop(columns=["difficulty"])

    # Encode categorical features: protocol_type, service, flag
    for col in ["protocol_type", "service", "flag"]:
        df[col] = df[col].astype(str)
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])

    # Normalize / clean label: make binary 0=normal, 1=attack
    df["label"] = df["label"].astype(str).str.strip().str.lower()
    df["label"] = df["label"].apply(lambda x: 0 if x == "normal" else 1)

    num_attacks = int(df["label"].sum())
    num_total = len(df)
    num_normals = num_total - num_attacks
    print(f"[dataset] total={num_total}  attacks={num_attacks}  normals={num_normals}")

    X = df.drop(columns=["label"])
    y = df["label"]

    # stratify by label to keep class balance in split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    # Reset indices for convenience
    return X_train.reset_index(drop=True), X_test.reset_index(drop=True), y_train.reset_index(drop=True), y_test.reset_index(drop=True)

if __name__ == "__main__":
    X_train, X_test, y_train, y_test = load_nsl_kdd()
    print("[dataset] sample rows:\n", X_train.head(2))
