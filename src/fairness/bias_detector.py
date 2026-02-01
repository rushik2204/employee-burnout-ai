"""
Fairness and Bias Detection for Burnout Prediction
Ensures ethical AI implementation
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
from fairlearn.metrics import demographic_parity_difference, equalized_odds_difference
from fairlearn.metrics import selection_rate, false_positive_rate, false_negative_rate
import matplotlib.pyplot as plt
import seaborn as sns

class BiasFairnessAnalyzer:
    """Analyze and detect bias in burnout prediction model"""
    
    def __init__(self):
        self.protected_attributes = ['gender', 'age_group', 'department', 'tenure_group']
        self.fairness_metrics = {}
        
    def analyze_bias(self, 
                    predictions: List[int], 
                    true_labels: List[int],
                    sensitive_features: pd.DataFrame) -> Dict[str, Dict[str, float]]:
        """Comprehensive bias analysis across protected groups"""
        
        bias_report = {}
        
        for attribute in self.protected_attributes:
            if attribute in sensitive_features.columns:
                bias_report[attribute] = self._analyze_attribute_bias(
                    predictions, true_labels, sensitive_features[attribute]
                )
        
        # Overall fairness score
        bias_report['overall_fairness'] = self._calculate_overall_fairness(bias_report)
        
        return bias_report
    
    def _analyze_attribute_bias(self, 
                               predictions: List[int], 
                               true_labels: List[int],
                               sensitive_attribute: pd.Series) -> Dict[str, float]:
        """Analyze bias for a specific protected attribute"""
        
        metrics = {}
        
        # Demographic Parity Difference
        dp_diff = demographic_parity_difference(
            true_labels, predictions, sensitive_features=sensitive_attribute
        )
        metrics['demographic_parity_difference'] = abs(dp_diff)
        
        # Equalized Odds Difference
        eo_diff = equalized_odds_difference(
            true_labels, predictions, sensitive_features=sensitive_attribute
        )
        metrics['equalized_odds_difference'] = abs(eo_diff)
        
        # Selection rates by group
        selection_rates = {}
        for group in sensitive_attribute.unique():
            group_mask = sensitive_attribute == group
            group_predictions = np.array(predictions)[group_mask]
            selection_rates[f'selection_rate_{group}'] = np.mean(group_predictions)
        
        metrics.update(selection_rates)
        
        # False positive/negative rates by group
        for group in sensitive_attribute.unique():
            group_mask = sensitive_attribute == group
            group_predictions = np.array(predictions)[group_mask]
            group_true = np.array(true_labels)[group_mask]
            
            if len(group_predictions) > 0:
                fpr = false_positive_rate(group_true, group_predictions)
                fnr = false_negative_rate(group_true, group_predictions)
                
                metrics[f'fpr_{group}'] = fpr
                metrics[f'fnr_{group}'] = fnr
        
        return metrics
    
    def _calculate_overall_fairness(self, bias_report: Dict) -> Dict[str, float]:
        """Calculate overall fairness metrics"""
        
        dp_differences = []
        eo_differences = []
        
        for attribute, metrics in bias_report.items():
            if attribute != 'overall_fairness':
                dp_differences.append(metrics.get('demographic_parity_difference', 0))
                eo_differences.append(metrics.get('equalized_odds_difference', 0))
        
        # Fairness thresholds (lower is better)
        dp_threshold = 0.1  # 10% difference threshold
        eo_threshold = 0.1  # 10% difference threshold
        
        avg_dp_diff = np.mean(dp_differences) if dp_differences else 0
        avg_eo_diff = np.mean(eo_differences) if eo_differences else 0
        
        # Fairness scores (0-100, higher is better)
        dp_fairness = max(0, 100 - (avg_dp_diff / dp_threshold * 100))
        eo_fairness = max(0, 100 - (avg_eo_diff / eo_threshold * 100))
        
        overall_fairness = (dp_fairness + eo_fairness) / 2
        
        return {
            'demographic_parity_fairness': dp_fairness,
            'equalized_odds_fairness': eo_fairness,
            'overall_fairness_score': overall_fairness,
            'fairness_level': self._get_fairness_level(overall_fairness)
        }
    
    def _get_fairness_level(self, fairness_score: float) -> str:
        """Categorize fairness level"""
        if fairness_score >= 90:
            return "Excellent"
        elif fairness_score >= 80:
            return "Good"
        elif fairness_score >= 70:
            return "Fair"
        elif fairness_score >= 60:
            return "Poor"
        else:
            return "Critical"
    
    def generate_fairness_report(self, bias_analysis: Dict) -> Dict[str, any]:
        """Generate comprehensive fairness report"""
        
        report = {
            'summary': {
                'overall_fairness_score': bias_analysis['overall_fairness']['overall_fairness_score'],
                'fairness_level': bias_analysis['overall_fairness']['fairness_level'],
                'attributes_analyzed': len([k for k in bias_analysis.keys() if k != 'overall_fairness'])
            },
            'recommendations': self._generate_fairness_recommendations(bias_analysis),
            'detailed_metrics': bias_analysis
        }
        
        return report
    
    def _generate_fairness_recommendations(self, bias_analysis: Dict) -> List[str]:
        """Generate recommendations to improve fairness"""
        
        recommendations = []
        
        overall_score = bias_analysis['overall_fairness']['overall_fairness_score']
        
        if overall_score < 70:
            recommendations.extend([
                "🚨 Critical: Significant bias detected in model predictions",
                "Consider rebalancing training data across protected groups",
                "Implement bias mitigation techniques (e.g., fairness constraints)",
                "Review feature selection to remove potentially discriminatory variables"
            ])
        elif overall_score < 85:
            recommendations.extend([
                "⚠️ Moderate bias detected - improvement needed",
                "Monitor model performance across different demographic groups",
                "Consider post-processing techniques to improve fairness"
            ])
        else:
            recommendations.append("✅ Model demonstrates good fairness characteristics")
        
        # Specific attribute recommendations
        for attribute, metrics in bias_analysis.items():
            if attribute != 'overall_fairness':
                dp_diff = metrics.get('demographic_parity_difference', 0)
                if dp_diff > 0.15:  # 15% threshold
                    recommendations.append(
                        f"High demographic parity difference detected for {attribute} - "
                        f"review selection rates across groups"
                    )
        
        # General recommendations
        recommendations.extend([
            "Regularly audit model predictions for bias",
            "Implement continuous monitoring of fairness metrics",
            "Ensure diverse representation in model development team",
            "Provide transparency in model decision-making process"
        ])
        
        return recommendations
    
    def create_bias_visualization(self, bias_analysis: Dict, save_path: Optional[str] = None):
        """Create visualizations for bias analysis"""
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Fairness and Bias Analysis Dashboard', fontsize=16, fontweight='bold')
        
        # Overall fairness score
        ax1 = axes[0, 0]
        overall_score = bias_analysis['overall_fairness']['overall_fairness_score']
        colors = ['red' if overall_score < 60 else 'orange' if overall_score < 80 else 'green']
        ax1.bar(['Overall Fairness'], [overall_score], color=colors)
        ax1.set_ylim(0, 100)
        ax1.set_ylabel('Fairness Score')
        ax1.set_title('Overall Fairness Score')
        
        # Demographic parity differences
        ax2 = axes[0, 1]
        attributes = [k for k in bias_analysis.keys() if k != 'overall_fairness']
        dp_diffs = [bias_analysis[attr].get('demographic_parity_difference', 0) for attr in attributes]
        ax2.bar(attributes, dp_diffs)
        ax2.set_ylabel('Demographic Parity Difference')
        ax2.set_title('Demographic Parity by Attribute')
        ax2.tick_params(axis='x', rotation=45)
        
        # Equalized odds differences
        ax3 = axes[1, 0]
        eo_diffs = [bias_analysis[attr].get('equalized_odds_difference', 0) for attr in attributes]
        ax3.bar(attributes, eo_diffs)
        ax3.set_ylabel('Equalized Odds Difference')
        ax3.set_title('Equalized Odds by Attribute')
        ax3.tick_params(axis='x', rotation=45)
        
        # Fairness level distribution
        ax4 = axes[1, 1]
        fairness_level = bias_analysis['overall_fairness']['fairness_level']
        levels = ['Critical', 'Poor', 'Fair', 'Good', 'Excellent']
        level_scores = [20 if fairness_level == level else 0 for level in levels]
        level_scores[levels.index(fairness_level)] = overall_score
        
        colors_map = {'Critical': 'red', 'Poor': 'orange', 'Fair': 'yellow', 'Good': 'lightgreen', 'Excellent': 'green'}
        bar_colors = [colors_map[level] for level in levels]
        ax4.bar(levels, level_scores, color=bar_colors)
        ax4.set_ylabel('Score')
        ax4.set_title('Fairness Level Classification')
        ax4.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig