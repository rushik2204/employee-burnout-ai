"""
Train the burnout prediction model
"""
import pandas as pd
import numpy as np
import sys
import os

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.feature_engineering import BurnoutFeatureExtractor
from data.sample_data_generator import SampleDataGenerator
from models.burnout_predictor import BurnoutPredictor
from fairness.bias_detector import BiasFairnessAnalyzer

def main():
    print("🔥 Training AI Burnout Detection Model")
    print("=" * 50)
    
    # Generate sample data if not exists
    data_file = 'data/sample_employees.csv'
    if not os.path.exists(data_file):
        print("📊 Generating sample dataset...")
        os.makedirs('data', exist_ok=True)
        generator = SampleDataGenerator()
        dataset = generator.generate_employee_dataset(n_employees=1000)
        dataset.to_csv(data_file, index=False)
        print(f"✅ Generated {len(dataset)} employee records")
    else:
        print("📊 Loading existing dataset...")
        dataset = pd.read_csv(data_file)
        print(f"✅ Loaded {len(dataset)} employee records")
    
    # Extract features
    print("\n🔧 Extracting features...")
    feature_extractor = BurnoutFeatureExtractor()
    
    features_list = []
    labels = []
    demographics = []
    
    for _, row in dataset.iterrows():
        try:
            # Parse JSON strings back to objects
            employee_data = {
                'work_logs': eval(row['work_logs']) if isinstance(row['work_logs'], str) else row['work_logs'],
                'messages': eval(row['messages']) if isinstance(row['messages'], str) else row['messages'],
                'tasks': eval(row['tasks']) if isinstance(row['tasks'], str) else row['tasks'],
                'calendar': eval(row['calendar']) if isinstance(row['calendar'], str) else row['calendar']
            }
            
            features = feature_extractor.extract_features(employee_data)
            features_list.append(features)
            labels.append(row['is_burnout'])
            
            demographics.append({
                'gender': row['gender'],
                'age_group': row['age_group'],
                'department': row['department'],
                'tenure_group': row['tenure_group']
            })
            
        except Exception as e:
            print(f"⚠️ Error processing employee {row['employee_id']}: {e}")
            continue
    
    # Convert to DataFrame
    features_df = pd.DataFrame(features_list)
    demographics_df = pd.DataFrame(demographics)
    
    print(f"✅ Extracted {len(features_df)} feature vectors")
    print(f"📈 Features: {list(features_df.columns)}")
    
    # Train model
    print("\n🤖 Training burnout prediction model...")
    predictor = BurnoutPredictor()
    
    training_results = predictor.train(features_df, labels)
    
    print("✅ Model training completed!")
    print(f"📊 Training Results:")
    for metric, value in training_results.items():
        print(f"   {metric}: {value:.3f}")
    
    # Save model
    model_path = 'models/burnout_predictor.joblib'
    os.makedirs('models', exist_ok=True)
    predictor.save_model(model_path)
    print(f"💾 Model saved to {model_path}")
    
    # Fairness analysis
    print("\n⚖️ Analyzing model fairness...")
    bias_analyzer = BiasFairnessAnalyzer()
    
    # Make predictions for fairness analysis
    predictions = []
    for _, features in features_df.iterrows():
        pred = predictor.predict_burnout_risk(features.to_dict())
        predictions.append(1 if pred['burnout_risk_score'] > 50 else 0)
    
    # Analyze bias
    bias_analysis = bias_analyzer.analyze_bias(predictions, labels, demographics_df)
    fairness_report = bias_analyzer.generate_fairness_report(bias_analysis)
    
    print("✅ Fairness analysis completed!")
    print(f"📊 Overall Fairness Score: {fairness_report['summary']['overall_fairness_score']:.1f}%")
    print(f"🏷️ Fairness Level: {fairness_report['summary']['fairness_level']}")
    
    # Print recommendations
    print("\n💡 Fairness Recommendations:")
    for rec in fairness_report['recommendations'][:5]:
        print(f"   • {rec}")
    
    # Test prediction
    print("\n🧪 Testing model with sample prediction...")
    sample_employee = dataset.iloc[0]
    
    # Use the first processed employee data for testing
    if features_list:
        sample_features = features_list[0]
        prediction = predictor.predict_burnout_risk(sample_features)
        
        print(f"✅ Sample Prediction:")
        print(f"   Employee ID: {sample_employee['employee_id']}")
        print(f"   Risk Score: {prediction['burnout_risk_score']}")
        print(f"   Risk Level: {prediction['risk_level']}")
        print(f"   Actual Burnout: {'Yes' if sample_employee['is_burnout'] else 'No'}")
    else:
        print("❌ No valid feature data available for testing")
    
    print("\n🎉 Model training and evaluation completed successfully!")
    print("🚀 You can now run the API and dashboard to use the trained model.")

if __name__ == "__main__":
    main()