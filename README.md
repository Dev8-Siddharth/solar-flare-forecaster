# ☀️ SW-2 | Solar Flare Probability Forecaster

## 📌 Overview
Solar flares can disrupt radio communication, damage satellites, and impact power grids. This project builds a machine learning pipeline to predict the probability of an **M-class or stronger** solar flare occurring within the next 24 hours.

This repository contains the complete workflow: from time-series feature engineering and model training (XGBoost) to a live, interactive dashboard built with Streamlit.

## 🚀 Features
- **Time-Series Data Processing:** Handles historical X-ray flux data, creating rolling averages, max values, and lag features while strictly preventing data leakage.
- **Rare Event Handling:** Uses `scale_pos_weight` in XGBoost to handle the extreme rarity of M-class flares (~1-5% of the data).
- **Evaluation Metrics:** Evaluates model performance against a baseline using **Brier Score** (for probabilistic accuracy) and **True Skill Statistic (TSS)** (standard in space weather forecasting).
- **Live Dashboard:** A Streamlit web app that displays current X-ray flux, the 24-hour flare probability, and a plain-text risk level (LOW, MODERATE, HIGH).

## 📂 Repository Structure
```text
solar-flare-forecaster/
│
├── Solar_Flare_Model.ipynb   # Jupyter Notebook: Data generation, feature engineering, model training & evaluation
├── dashboard.py              # Streamlit dashboard script
├── dashboard_data.csv        # Output data from the model used by the dashboard (gitignored in production)
└── README.md                 # Project documentation
