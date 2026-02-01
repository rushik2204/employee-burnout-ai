# AI Burnout Detection System

An ethical AI system that predicts employee burnout risk using behavioral work patterns (no medical data).

## Features
- **Burnout Risk Scoring**: ML model predicting burnout probability
- **Behavioral Analysis**: Working hours, response delays, task switching, calendar overload
- **Personalized Prevention**: Custom recommendations based on risk factors
- **Fairness & Bias Analysis**: Ethical AI implementation with bias detection
- **Privacy-First**: No medical or personal sensitive data collection

## Tech Stack
- Python 3.9+
- scikit-learn, pandas, numpy
- FastAPI for REST API
- Streamlit for dashboard
- Docker for deployment

## Quick Start
```bash
pip install -r requirements.txt
python src/main.py
```

## Project Structure
```
├── src/
│   ├── data/           # Data processing & feature engineering
│   ├── models/         # ML models & training
│   ├── api/           # FastAPI endpoints
│   ├── dashboard/     # Streamlit dashboard
│   └── fairness/      # Bias detection & fairness metrics
├── tests/             # Unit tests
├── data/              # Sample datasets
└── docs/              # Documentation
```

## Key Metrics
- Burnout risk score (0-100)
- Feature importance analysis
- Fairness metrics across demographics
- Model performance metrics

## Ethical Considerations
- No medical data collection
- Transparent scoring methodology
- Bias detection across protected groups
- Employee consent & data privacy