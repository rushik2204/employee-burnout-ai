"""
Burnout Prediction Model
ML model for predicting employee burnout risk
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, roc_auc_score
import joblib
from typing import Dict, List, Tuple, Optional
import shap

class BurnoutPredictor:
    """Machine Learning model for burnout prediction"""
    
    def __init__(self):
        self.model = GradientBoostingClassifier(
            n_estimators=100,
            learning_rate=0.1,
            max_depth=6,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.feature_names = []
        self.is_trained = False
        self.explainer = None
        
    def train(self, features_df: pd.DataFrame, labels: List[int]) -> Dict[str, float]:
        """Train the burnout prediction model"""
        self.feature_names = list(features_df.columns)
        
        # Scale features
        X_scaled = self.scaler.fit_transform(features_df)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, labels, test_size=0.2, random_state=42, stratify=labels
        )
        
        # Train model
        self.model.fit(X_train, y_train)
        
        # Evaluate
        train_score = self.model.score(X_train, y_train)
        test_score = self.model.score(X_test, y_test)
        
        # Cross-validation
        cv_scores = cross_val_score(self.model, X_scaled, labels, cv=5)
        
        # ROC AUC
        y_pred_proba = self.model.predict_proba(X_test)[:, 1]
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        
        # SHAP explainer for interpretability
        self.explainer = shap.TreeExplainer(self.model)
        
        self.is_trained = True
        
        return {
            'train_accuracy': train_score,
            'test_accuracy': test_score,
            'cv_mean': cv_scores.mean(),
            'cv_std': cv_scores.std(),
            'roc_auc': roc_auc
        }
    
    def predict_burnout_risk(self, features: Dict[str, float]) -> Dict[str, float]:
        """Predict burnout risk for an employee"""
        if not self.is_trained:
            raise ValueError("Model must be trained before making predictions")
        
        # Convert to DataFrame and scale
        features_df = pd.DataFrame([features], columns=self.feature_names)
        features_scaled = self.scaler.transform(features_df)
        
        # Predict probability
        burnout_probability = self.model.predict_proba(features_scaled)[0, 1]
        risk_score = int(burnout_probability * 100)
        
        # Get feature importance for this prediction
        shap_values = self.explainer.shap_values(features_scaled)[0]
        feature_importance = dict(zip(self.feature_names, shap_values))
        
        # Risk level categorization
        if risk_score < 30:
            risk_level = "Low"
        elif risk_score < 60:
            risk_level = "Moderate"
        elif risk_score < 80:
            risk_level = "High"
        else:
            risk_level = "Critical"
        
        return {
            'burnout_risk_score': risk_score,
            'risk_level': risk_level,
            'probability': burnout_probability,
            'feature_importance': feature_importance,
            'top_risk_factors': self._get_top_risk_factors(feature_importance)
        }
    
    def _get_top_risk_factors(self, feature_importance: Dict[str, float]) -> List[Dict[str, str]]:
        """Get top contributing risk factors"""
        # Sort by absolute importance
        sorted_features = sorted(
            feature_importance.items(), 
            key=lambda x: abs(x[1]), 
            reverse=True
        )[:5]
        
        risk_factor_mapping = {
            'avg_daily_hours': 'Long working hours',
            'weekend_work_ratio': 'Excessive weekend work',
            'late_night_hours': 'Late night work patterns',
            'avg_response_delay_hours': 'Delayed communication responses',
            'task_switches_per_hour': 'Frequent task switching',
            'calendar_overload_score': 'Calendar overload',
            'meeting_density': 'Too many meetings',
            'work_life_balance_score': 'Poor work-life balance'
        }
        
        top_factors = []
        for feature, importance in sorted_features:
            if importance > 0:  # Only positive contributors to burnout risk
                factor_name = risk_factor_mapping.get(feature, feature.replace('_', ' ').title())
                impact = "High" if abs(importance) > 0.1 else "Medium" if abs(importance) > 0.05 else "Low"
                top_factors.append({
                    'factor': factor_name,
                    'impact': impact,
                    'importance_score': round(importance, 3)
                })
        
        return top_factors
    
    def get_prevention_tips(self, risk_factors: List[Dict[str, str]]) -> List[str]:
        """Generate personalized prevention tips based on risk factors"""
        tips = []
        
        factor_tips = {
            'Long working hours': [
                "Set clear boundaries for work hours",
                "Use time-blocking to manage tasks efficiently",
                "Take regular breaks every 90 minutes"
            ],
            'Excessive weekend work': [
                "Establish 'no work' weekends",
                "Plan leisure activities to protect personal time",
                "Communicate availability boundaries to team"
            ],
            'Late night work patterns': [
                "Create a consistent evening routine",
                "Set device curfews to improve sleep",
                "Prioritize tasks to avoid late-night work"
            ],
            'Frequent task switching': [
                "Use time-blocking for focused work",
                "Batch similar tasks together",
                "Minimize notifications during deep work"
            ],
            'Calendar overload': [
                "Review and decline non-essential meetings",
                "Block focus time in your calendar",
                "Suggest asynchronous alternatives when possible"
            ],
            'Too many meetings': [
                "Implement 'no meeting' days or hours",
                "Question the necessity of each meeting",
                "Use meeting-free time for deep work"
            ]
        }
        
        for factor in risk_factors[:3]:  # Top 3 factors
            factor_name = factor['factor']
            if factor_name in factor_tips:
                tips.extend(factor_tips[factor_name])
        
        # Add general wellness tips
        tips.extend([
            "Practice mindfulness or meditation",
            "Maintain regular exercise routine",
            "Ensure adequate sleep (7-9 hours)",
            "Connect with colleagues and build support networks"
        ])
        
        return tips[:8]  # Return top 8 tips
    
    def save_model(self, filepath: str):
        """Save trained model to disk"""
        if not self.is_trained:
            raise ValueError("Cannot save untrained model")
        
        model_data = {
            'model': self.model,
            'scaler': self.scaler,
            'feature_names': self.feature_names,
            'explainer': self.explainer
        }
        joblib.dump(model_data, filepath)
    
    def load_model(self, filepath: str):
        """Load trained model from disk"""
        model_data = joblib.load(filepath)
        self.model = model_data['model']
        self.scaler = model_data['scaler']
        self.feature_names = model_data['feature_names']
        self.explainer = model_data['explainer']
        self.is_trained = True