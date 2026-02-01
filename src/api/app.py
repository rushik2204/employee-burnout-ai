"""
FastAPI Application for Burnout Detection System
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import sys
import os

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.feature_engineering import BurnoutFeatureExtractor
from models.burnout_predictor import BurnoutPredictor
from fairness.bias_detector import BiasFairnessAnalyzer

app = FastAPI(
    title="AI Burnout Detection System",
    description="Ethical AI system for predicting employee burnout risk",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
feature_extractor = BurnoutFeatureExtractor()
burnout_predictor = BurnoutPredictor()
bias_analyzer = BiasFairnessAnalyzer()

# Pydantic models
class EmployeeData(BaseModel):
    employee_id: str
    work_logs: List[Dict]
    messages: List[Dict]
    tasks: List[Dict]
    calendar: List[Dict]
    demographics: Optional[Dict] = None

class BurnoutPredictionResponse(BaseModel):
    employee_id: str
    burnout_risk_score: int
    risk_level: str
    probability: float
    top_risk_factors: List[Dict]
    prevention_tips: List[str]
    feature_importance: Dict[str, float]

@app.get("/")
async def root():
    return {
        "message": "🔥 AI Burnout Detection System API",
        "version": "1.0.0",
        "endpoints": {
            "predict": "/predict",
            "health": "/health",
            "model_info": "/model/info"
        }
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "model_trained": burnout_predictor.is_trained,
        "features_available": len(feature_extractor.feature_names)
    }

@app.post("/predict", response_model=BurnoutPredictionResponse)
async def predict_burnout(employee_data: EmployeeData):
    """Predict burnout risk for an employee"""
    try:
        # Extract features
        features = feature_extractor.extract_features({
            'work_logs': employee_data.work_logs,
            'messages': employee_data.messages,
            'tasks': employee_data.tasks,
            'calendar': employee_data.calendar
        })
        
        # For demo purposes, use a simple rule-based prediction if model not trained
        if not burnout_predictor.is_trained:
            prediction = _demo_prediction(features)
        else:
            prediction = burnout_predictor.predict_burnout_risk(features)
        
        # Generate prevention tips
        prevention_tips = burnout_predictor.get_prevention_tips(
            prediction.get('top_risk_factors', [])
        )
        
        return BurnoutPredictionResponse(
            employee_id=employee_data.employee_id,
            burnout_risk_score=prediction['burnout_risk_score'],
            risk_level=prediction['risk_level'],
            probability=prediction['probability'],
            top_risk_factors=prediction.get('top_risk_factors', []),
            prevention_tips=prevention_tips,
            feature_importance=prediction.get('feature_importance', {})
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

def _demo_prediction(features: Dict[str, float]) -> Dict:
    """Demo prediction logic when model is not trained"""
    # Simple rule-based scoring for demo
    risk_score = 0
    
    # Working hours risk
    if features.get('avg_daily_hours', 0) > 9:
        risk_score += 25
    elif features.get('avg_daily_hours', 0) > 8:
        risk_score += 15
    
    # Weekend work risk
    if features.get('weekend_work_ratio', 0) > 0.2:
        risk_score += 20
    
    # Late night work risk
    if features.get('late_night_hours', 0) > 0.1:
        risk_score += 15
    
    # Meeting overload risk
    if features.get('calendar_overload_score', 0) > 0.7:
        risk_score += 20
    
    # Task switching risk
    if features.get('task_switches_per_hour', 0) > 3:
        risk_score += 10
    
    # Response delay risk
    if features.get('avg_response_delay_hours', 0) > 4:
        risk_score += 10
    
    risk_score = min(risk_score, 100)
    
    # Risk level
    if risk_score < 30:
        risk_level = "Low"
    elif risk_score < 60:
        risk_level = "Moderate"
    elif risk_score < 80:
        risk_level = "High"
    else:
        risk_level = "Critical"
    
    # Top risk factors (simplified)
    top_factors = []
    if features.get('avg_daily_hours', 0) > 8:
        top_factors.append({
            'factor': 'Long working hours',
            'impact': 'High',
            'importance_score': 0.3
        })
    if features.get('calendar_overload_score', 0) > 0.5:
        top_factors.append({
            'factor': 'Calendar overload',
            'impact': 'Medium',
            'importance_score': 0.2
        })
    
    return {
        'burnout_risk_score': risk_score,
        'risk_level': risk_level,
        'probability': risk_score / 100.0,
        'top_risk_factors': top_factors,
        'feature_importance': features
    }

@app.get("/model/info")
async def model_info():
    """Get model information and statistics"""
    return {
        "model_type": "Gradient Boosting Classifier",
        "features": feature_extractor.feature_names,
        "is_trained": burnout_predictor.is_trained,
        "fairness_analysis": "Bias detection enabled",
        "privacy_compliance": "No medical data collected"
    }

@app.post("/analyze/fairness")
async def analyze_fairness(data: Dict):
    """Analyze model fairness and bias"""
    try:
        # This would typically use real prediction data
        # For demo, return sample fairness analysis
        sample_analysis = {
            "overall_fairness": {
                "overall_fairness_score": 85.2,
                "fairness_level": "Good",
                "demographic_parity_fairness": 87.5,
                "equalized_odds_fairness": 82.9
            },
            "gender": {
                "demographic_parity_difference": 0.08,
                "equalized_odds_difference": 0.06
            },
            "age_group": {
                "demographic_parity_difference": 0.12,
                "equalized_odds_difference": 0.09
            }
        }
        
        fairness_report = bias_analyzer.generate_fairness_report(sample_analysis)
        return fairness_report
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Fairness analysis failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)