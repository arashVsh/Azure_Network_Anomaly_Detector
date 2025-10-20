from flask import Flask, request, jsonify
import joblib, numpy as np, json

app = Flask(__name__)
model = joblib.load("azure_function_app/HttpTrigger1/network_detector.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        X = np.array(list(data.values())).reshape(1, -1)
        pred = model.predict(X)[0]
        return jsonify({"prediction": "attack" if pred == 1 else "normal"})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/", methods=["GET"])
def home():
    return "Azure Network Anomaly Detector API is running."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
