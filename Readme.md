# Credit Card Default Prediction API

A production-ready FastAPI-based machine learning service for predicting credit card default probabilities using multiple ML models.

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Installation & Setup](#installation--setup)
- [Docker Deployment](#docker-deployment)
- [Usage Examples](#usage-examples)
- [Additional Professional Enhancements](#additional-professional-enhancements)

---

## 🎯 Project Overview

This project is a RESTful API service that predicts the likelihood of credit card default using three different machine learning models:

- **Artificial Neural Network (ANN)** - Deep learning model built with TensorFlow/Keras
- **Logistic Regression** - Traditional statistical model
- **Random Forest** - Ensemble learning method

The API accepts customer credit information and returns probability predictions, enabling financial institutions to assess credit risk in real-time.

### Problem Statement

Credit card default prediction is a critical task for financial institutions to minimize risk and losses. This API provides a scalable solution for evaluating customer creditworthiness based on historical payment data, bill amounts, and demographic information.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Multi-Model Support** | Three different ML models for diverse prediction approaches |
| **RESTful API** | Standard HTTP methods with JSON responses |
| **Input Validation** | Pydantic-based request validation with automatic documentation |
| **Real-time Predictions** | Fast inference for immediate credit risk assessment |
| **Model Scalability** | Support for both scaled and non-scaled input features |
| **Auto-Documentation** | Interactive API docs via Swagger UI |
| **Docker Support** | Containerized deployment with Docker Compose |
| **PostgreSQL Database** | Production-ready database integration |

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| **FastAPI** | Modern, high-performance web framework |
| **TensorFlow/Keras** | ANN model training and inference |
| **Scikit-learn** | Logistic Regression and Random Forest models |
| **Pandas** | Data manipulation and preprocessing |
| **Joblib** | Model serialization and loading |
| **Pydantic** | Data validation and settings management |
| **PostgreSQL** | Database for production deployments |
| **Docker** | Containerization and deployment |

---

## 📂 Project Structure

```
Project/
│
├── main.py                 # Application entry point
├── Project.md             # This file
├── Readme.md              # Basic project readme
├── .gitignore             # Git ignore rules
├── dockerfile             # Docker image configuration
├── docker-compose.yml     # Docker Compose orchestration
│
├── db/
│   ├── model.py           # Database models (reserved for future use)
│   ├── schemas.py         # Pydantic request/response schemas
│   └── database.py        # Database connection utilities
│
├── model/
│   ├── ANN.keras          # Trained ANN model
│   ├── Logistic_Model.pkl # Trained Logistic Regression model
│   ├── Random_Forest_Model.pkl # Trained Random Forest model
│   ├── scaler.pkl         # Feature scaler for normalized models
│   ├── ML.py              # ML prediction wrapper class
│   └── README.md          # Model training documentation
│
├── router/
│   ├── user.py            # User authentication routes
│   └── v1/
│       └── predict.py     # ML prediction endpoints
│
└── auth/
    ├── jwt.py             # JWT authentication
    └── oauth2.py          # OAuth2 configuration
```

### Directory Descriptions

| Directory/File | Description |
|---------------|-------------|
| `main.py` | FastAPI application initialization and router registration |
| `dockerfile` | Docker image build configuration |
| `docker-compose.yml` | Multi-container Docker orchestration |
| `db/` | Database-related files (schemas for request validation) |
| `model/` | Trained ML models and prediction logic |
| `router/` | API route definitions and endpoint handlers |
| `auth/` | Authentication and authorization utilities |

---

## 🌐 API Endpoints

### Base URL
```
http://localhost:8000
```

### Interactive Documentation
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Endpoints

#### 1. Home
```
GET /
```
Returns a welcome message.

**Response:**
```
json
"Hello World"
```

---

#### 2. ANN Prediction
```
POST /predict/ann
```
Predict using Artificial Neural Network model.

**Request Body:**
```
json
{
    "LIMIT_BAL": 200000,
    "AGE": 30,
    "PAY_0": 0,
    "PAY_2": 0,
    "PAY_3": 0,
    "PAY_4": 0,
    "PAY_5": 0,
    "PAY_6": 0,
    "BILL_AMT1": 50000,
    "BILL_AMT2": 48000,
    "BILL_AMT3": 47000,
    "BILL_AMT4": 46000,
    "BILL_AMT5": 45000,
    "BILL_AMT6": 44000,
    "PAY_AMT1": 10000,
    "PAY_AMT2": 9000,
    "PAY_AMT3": 8000,
    "PAY_AMT4": 7000,
    "PAY_AMT5": 6000,
    "PAY_AMT6": 5000,
    "SEX_2": 1,
    "EDU_1": 0,
    "EDU_2": 1,
    "EDU_3": 0,
    "EDU_4": 0,
    "EDU_5": 0,
    "EDU_6": 0,
    "MAR_1": 1,
    "MAR_2": 0,
    "MAR_3": 0
}
```

**Response:**
```
json
{
    "prediction": [0]
}
```

---

#### 3. Logistic Regression Prediction
```
POST /predict/logistic
```
Predict using Logistic Regression model.

**Request Body:** Same as ANN prediction

**Response:**
```
json
{
    "prediction": [0]
}
```

---

#### 4. Random Forest Prediction
```
POST /predict/random-forest
```
Predict using Random Forest model.

**Request Body:** Same as ANN prediction

**Response:**
```
json
{
    "prediction": [0]
}
```

### Response Interpretation

| Prediction | Meaning |
|------------|---------|
| `0` | No default predicted |
| `1` | Default predicted |

---

## 💻 Installation & Setup

### Prerequisites

- Python 3.8+
- pip or conda package manager
- Docker & Docker Compose (for containerized deployment)

### 1. Clone the Repository

```
bash
git clone <repository-url>
cd Project
```

### 2. Create Virtual Environment

**Using venv:**
```
bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
```

**Using conda:**
```
bash
conda create -n credit-prediction python=3.10
conda activate credit-prediction
```

### 3. Install Dependencies

```
bash
pip install -r requirements.txt
```

**Required packages:**
```
fastapi
uvicorn
tensorflow
scikit-learn
pandas
joblib
pydantic
numpy
```

### 4. Run the Application

```
bash
# Development server
uvicorn main:app --reload

# Production server
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 5. Access the API

- API Base: `http://localhost:8000`
- Swagger Docs: `http://localhost:8000/docs`
- ReDoc Docs: `http://localhost:8000/redoc`

---

## 🐳 Docker Deployment

### Prerequisites

- Docker Engine 20.10+
- Docker Compose 2.0+

### Quick Start with Docker Compose

1. **Build and run all services:**

```
bash
docker-compose up --build
```

2. **Run in detached mode:**

```
bash
docker-compose up -d
```

3. **View logs:**

```
bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f fastapi-app
docker-compose logs -f db
```

4. **Stop services:**

```
bash
docker-compose down
```

### Building Docker Image Manually

1. **Build the image:**

```
bash
docker build -t credit-prediction-api .
```

2. **Run the container:**

```
bash
docker run -d \
  --name credit-prediction-api \
  -p 8000:8000 \
  -v ./model:/app/model \
  -v ./logs:/app/logs \
  credit-prediction-api
```

### Docker Environment Variables

The following environment variables can be configured:

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_NAME` | Credit Default Prediction API | Application name |
| `APP_VERSION` | 1.0.0 | Application version |
| `HOST` | 0.0.0.0 | Server host |
| `PORT` | 8000 | Server port |
| `LOG_LEVEL` | INFO | Logging level |
| `DATABASE_URL` | postgresql://postgres:postgres123@db:5432/fastapi_db | Database connection string |

### Accessing Services

| Service | URL |
|---------|-----|
| API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| PostgreSQL | localhost:5432 |

### Useful Docker Commands

```
bash
# Rebuild containers
docker-compose build --no-cache

# Restart a specific service
docker-compose restart fastapi-app

# Access container shell
docker exec -it fastapi_container bash

# Check container status
docker-compose ps

# View resource usage
docker stats
```

### Production Considerations

- Update default database credentials in production
- Enable HTTPS/TLS for production deployments
- Configure proper logging and monitoring
- Use Docker secrets for sensitive data
- Consider using a reverse proxy (nginx) for load balancing

---

## 📖 Usage Examples

### Using cURL

```
bash
# ANN Prediction
curl -X POST "http://localhost:8000/predict/ann" \
  -H "Content-Type: application/json" \
  -d '{
    "LIMIT_BAL": 200000,
    "AGE": 30,
    "PAY_0": 0,
    "PAY_2": 0,
    "PAY_3": 0,
    "PAY_4": 0,
    "PAY_5": 0,
    "PAY_6": 0,
    "BILL_AMT1": 50000,
    "BILL_AMT2": 48000,
    "BILL_AMT3": 47000,
    "BILL_AMT4": 46000,
    "BILL_AMT5": 45000,
    "BILL_AMT6": 44000,
    "PAY_AMT1": 10000,
    "PAY_AMT2": 9000,
    "PAY_AMT3": 8000,
    "PAY_AMT4": 7000,
    "PAY_AMT5": 6000,
    "PAY_AMT6": 5000,
    "SEX_2": 1,
    "EDU_1": 0,
    "EDU_2": 1,
    "EDU_3": 0,
    "EDU_4": 0,
    "EDU_5": 0,
    "EDU_6": 0,
    "MAR_1": 1,
    "MAR_2": 0,
    "MAR_3": 0
  }'
```

### Using Python Requests

```
python
import requests

url = "http://localhost:8000/predict/ann"

data = {
    "LIMIT_BAL": 200000,
    "AGE": 30,
    "PAY_0": 0,
    "PAY_2": 0,
    "PAY_3": 0,
    "PAY_4": 0,
    "PAY_5": 0,
    "PAY_6": 0,
    "BILL_AMT1": 50000,
    "BILL_AMT2": 48000,
    "BILL_AMT3": 47000,
    "BILL_AMT4": 46000,
    "BILL_AMT5": 45000,
    "BILL_AMT6": 44000,
    "PAY_AMT1": 10000,
    "PAY_AMT2": 9000,
    "PAY_AMT3": 8000,
    "PAY_AMT4": 7000,
    "PAY_AMT5": 6000,
    "PAY_AMT6": 5000,
    "SEX_2": 1,
    "EDU_1": 0,
    "EDU_2": 1,
    "EDU_3": 0,
    "EDU_4": 0,
    "EDU_5": 0,
    "EDU_6": 0,
    "MAR_1": 1,
    "MAR_2": 0,
    "MAR_3": 0
}

response = requests.post(url, json=data)
print(response.json())
```

---
