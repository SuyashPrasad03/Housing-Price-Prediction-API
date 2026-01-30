# 🏠 End-to-End Housing Price Prediction API

![Python](https://img.shields.io/badge/Python-3.9-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68-green)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![CI/CD](https://img.shields.io/badge/GitHub%20Actions-Active-orange)

A production-ready Machine Learning microservice that predicts California housing prices. This project demonstrates the transition from a static Jupyter Notebook to a scalable, containerized REST API with automated testing.

## 🚀 Key Features
- **ML Engine:** Random Forest Regressor (Scikit-Learn) optimized for the California Housing dataset.
- **API Layer:** High-performance REST API built with **FastAPI**.
- **Containerization:** Fully Dockerized for consistent deployment across environments.
- **CI/CD Pipeline:** Automated testing and model integrity checks using **GitHub Actions**.
- **Input Validation:** Strict Pydantic schemas to ensure data quality.

## 🛠️ Tech Stack
- **Language:** Python 3.9
- **ML Framework:** Scikit-Learn, Pandas, NumPy
- **Web Framework:** FastAPI, Uvicorn
- **DevOps:** Docker, GitHub Actions

## 📂 Project Structure
```bash
housing_price_api/
├── .github/workflows/   # CI/CD Pipeline configuration
├── model/               # Serialized ML models (compressed)
├── src/
│   ├── app.py           # FastAPI application entry point
│   ├── train.py         # Model training script
│   └── test_training.py # Unit tests for model integrity
├── Dockerfile           # Container build instructions
├── requirements.txt     # Python dependencies
└── README.md            # Documentation