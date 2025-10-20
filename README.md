# Azure Network Anomaly Detector

A production-ready **network anomaly detection API** powered by machine learning and Flask, deployable both locally and on Microsoft Azure App Service.  
It classifies network traffic as *normal* or *attack* based on statistical and categorical network features.

---

## Features

- Machine learning model (RandomForest) trained on NSL-KDD dataset (120K+ samples)
- Real-time classification via REST API
- Cloud-deployable on Azure App Service (Free Tier)
- Integrated local testing scripts (`infer_local.py`, `sample_attack.json`, `sample_normal.json`)
- Compatible with Python 3.10+

---

## Project Structure

```
Azure_Network_Anomaly_Detector/
│
├── app.py                  # Flask API (main application)
├── train_detector.py       # Model training and evaluation script
├── dataset_loader.py       # Dataset loading and preprocessing module
├── infer_local.py          # Local testing and evaluation
├── network_detector.pkl    # Trained RandomForest model
├── sample_attack.json      # Example attack network input
├── sample_normal.json      # Example normal network input
├── requirements.txt        # Dependencies
└── README.md               # Project documentation
```

---

## 1. Run Locally

### **Setup**
```bash
git clone https://github.com/arashVsh/Azure_Network_Anomaly_Detector.git
cd Azure_Network_Anomaly_Detector
python -m venv .venv
.venv\Scripts\activate   # On Windows
source .venv/bin/activate  # On macOS/Linux
pip install -r requirements.txt
```

### **Train the Model**
```bash
python train_detector.py
```
This downloads the NSL-KDD dataset, preprocesses it, trains a Random Forest model, and saves it as `network_detector.pkl`.

### **Run the API**
```bash
python app.py
```
Visit:
```
http://127.0.0.1:8080/predict
```

Example POST request:
```bash
curl -X POST http://127.0.0.1:8080/predict      -H "Content-Type: application/json"      -d @sample_attack.json
```

Response:
```json
{"prediction": "attack"}
```

---

## 2. Testing the Model Locally

Run the prebuilt test script to verify both attack and normal samples:

```bash
python infer_local.py
```
Expected output includes model accuracy, precision, recall, and F1-score on test data.

---

## 3. Deploy to Microsoft Azure

### **Prerequisites**
- Azure account with App Service access (Free Tier available)
- Azure CLI installed and configured:
  ```bash
  az login
  ```

### **Deployment Steps**
```bash
az group create --name myRG --location eastus
az webapp up --name azure-threat-detector --resource-group myRG --runtime "PYTHON:3.10" --sku F1
```
Once deployment completes, access your app at:
```
https://azure-threat-detector.azurewebsites.net/predict
```

---

## 4. Example API Endpoints

| Endpoint | Method | Description |
|-----------|--------|-------------|
| `/predict` | POST | Classify input network traffic (JSON format) |

Example `/predict` request:
```json
{
  "duration": 0.0,
  "protocol_type": 1.0,
  "service": 55.0,
  "flag": 5.0,
  "src_bytes": 0.0,
  "dst_bytes": 0.0,
  "count": 270.0,
  "srv_count": 20.0,
  "serror_rate": 1.0,
  "srv_serror_rate": 1.0,
  "dst_host_count": 255.0,
  "dst_host_srv_count": 8.0
}
```

Example response:
```json
{"prediction": "attack"}
```

---

## 5. Model File (`network_detector.pkl`)

This pickle contains:
- `model`: trained RandomForest classifier  
- `feature_columns`: encoded network features used during training

It is automatically loaded when the Flask app starts.

---

## 6. Troubleshooting

| Issue | Possible Cause | Solution |
|--------|----------------|-----------|
| `FileNotFoundError: network_detector.pkl` | Model not trained yet | Run `python train_detector.py` |
| Azure webapp fails to start | Missing or incompatible packages | Check `requirements.txt` and redeploy |
| Dataset not found | Internet connection issue | The loader automatically downloads NSL-KDD on first run |

---

## License
This project is provided for educational and research purposes.  
You may fork, extend, or deploy under your own Azure account.

---

## Author
Developed by **Arash** — Graduate Researcher in Adversarial Machine Learning  
Focused on cloud-based machine learning systems and real-world cybersecurity applications.
