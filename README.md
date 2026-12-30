# AI-Powered Cloud Security Threat Detection Platform

An intelligent cloud security monitoring platform that analyzes AWS CloudTrail logs using rule-based detection and Machine Learning to identify potentially suspicious activities.

## Live Demo

- **Frontend Dashboard:** https://ai-cloud-threat-detection.vercel.app/
- **Backend API:** https://ai-cloud-threat-detection.onrender.com/
- **API Documentation:** https://ai-cloud-threat-detection.onrender.com/docs
- **Health Check:** https://ai-cloud-threat-detection.onrender.com/health

> Note: The backend runs on Render's free instance and may take some time to wake up after inactivity.

## Project Overview

This project aims to detect unusual activities in cloud environments by analyzing AWS CloudTrail events.

It combines traditional security rules with an Isolation Forest anomaly detection model. Detected alerts are exposed through a FastAPI backend and stored in a PostgreSQL database.

## Key Features

- AWS CloudTrail JSON log processing
- Rule-based security threat detection
- Machine Learning-based anomaly detection
- Isolation Forest model training
- Synthetic ML model evaluation
- REST API using FastAPI
- PostgreSQL database integration
- Security alert storage and retrieval
- API documentation through Swagger UI

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn, Isolation Forest |
| Data Processing | Pandas, NumPy |
| Backend | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| API Testing | Swagger UI |
| Version Control | Git and GitHub |
| Cloud Platform | AWS |

## System Architecture

1. AWS CloudTrail logs are provided as JSON input.
2. The log processor extracts relevant security events.
3. The rule-based engine checks for suspicious activities.
4. The ML module extracts features and predicts anomalies.
5. Detected alerts are stored in PostgreSQL.
6. FastAPI provides endpoints to analyze logs and retrieve alerts.

## Machine Learning Approach

The project uses the Isolation Forest algorithm to identify unusual cloud activity.

The model analyzes these features:

- Total events
- Failed logins
- Sensitive operations
- Unique users
- Unique event types
- Unique regions

The current model uses synthetically generated training and evaluation data for development and testing. Its evaluation results should not be interpreted as real-world detection accuracy.

## Model Evaluation

The Isolation Forest model is evaluated using a synthetically generated test dataset containing 2,000 samples:

- 1,000 normal activity samples
- 1,000 anomalous activity samples

### Evaluation Metrics

| Metric | Result |
|---|---:|
| Accuracy | 98.40% |
| Precision | 96.90% |
| Recall | 100% |
| F1 Score | 98.43% |
| False Positive Rate | 3.20% |

These results represent a synthetic evaluation only. The normal test samples are generated using the same data-generation approach as the training data, while anomalous samples are deliberately generated with elevated activity values. Therefore, these metrics should not be interpreted as real-world detection performance.

### Evaluation Reports

The project generates two CSV reports:

- `reports/evaluation_predictions.csv` — actual labels, predicted labels, and anomaly scores for each test sample.
- `reports/evaluation_metrics.csv` — performance metrics and confusion matrix counts.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| POST | `/analyze` | Analyze CloudTrail logs |
| GET | `/alerts` | Retrieve stored security alerts |

Interactive API documentation:

`http://127.0.0.1:8000/docs`

## Project Structure

```text
AI-Cloud-Threat-Detection/
│
├── backend/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── log_processor.py
│   ├── security_analyzer.py
│   └── threat_detection.py
│
├── ml/
│   ├── train_model.py
│   ├── predict_anomaly.py
│   ├── feature_engineering.py
│   ├── evaluate_model.py
│   └── saved_models/
│
├── sample_logs/
│   └── cloudtrail_sample.json
│
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nild3011-prog/ai-cloud-threat-detection.git
cd ai-cloud-threat-detection
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure your PostgreSQL connection:

```env
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
DB_NAME=cloud_security_db
```

Never commit your `.env` file or database credentials to GitHub.

### 5. Train the Machine Learning model

```bash
python -m ml.train_model
```

### 6. Start the API server

```bash
python -m uvicorn backend.main:app --reload
```

### 7. Open API documentation

Visit:

`http://127.0.0.1:8000/docs`

## Current Project Status

The project currently includes CloudTrail log processing, rule-based detection, ML anomaly detection, a FastAPI backend, PostgreSQL alert storage, and synthetic model evaluation.

Further improvements will focus on realistic security datasets, model validation, cloud deployment, and monitoring.

## Disclaimer

This is an educational and portfolio development project. The current ML model uses synthetic data and has not been validated for production cloud security monitoring.

## Author

**Nilesh Deshmukh**

GitHub: https://github.com/nild3011-prog

## Dashboard Preview

### 1. CloudGuard Main Dashboard
![CloudGuard Dashboard](docs/cloudguard-dashboard.png)

### 2. Security Analytics
![CloudGuard Analytics](docs/cloudguard-dashboard-1.png)

### 3. Security Alerts
![CloudGuard Security Alerts](docs/cloudguard-dashboard-2.png)