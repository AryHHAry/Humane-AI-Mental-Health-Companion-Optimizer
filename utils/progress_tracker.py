"""
Progress Tracker Module
Monitor progress anxiety reduction dan learning evolution (single/double-loop)
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List
import datetime

class ProgressTracker:
    """
    Tracker untuk monitoring progress mental health dan learning evolution
    """
    
    def __init__(self, session_data: List[Dict]):
        self.session_data = session_data
    
    def estimate_anxiety_level(self, session: Dict) -> float:
        """
        Estimate anxiety level dari session data
        Based on risk score dan sentiment
        
        Returns:
            Anxiety level 0-10 scale
        """
        risk_score = session.get('risk_score', 0.5)
        sentiment = session.get('response', {}).get('sentiment', {})
        
        # Convert risk (0-1) to anxiety (0-10)
        anxiety_from_risk = risk_score * 10
        
        # Adjust based on sentiment
        if sentiment:
            compound = sentiment.get('compound', 0)
            # Negative sentiment indicates higher anxiety
            anxiety_adjustment = (1 - compound) * 2  # -1 to 1 -> 0 to 4
            anxiety_level = (anxiety_from_risk + anxiety_adjustment) / 2
        else:
            anxiety_level = anxiety_from_risk
        
        return np.clip(anxiety_level, 0, 10)
    
    def calculate_progress(self) -> Dict:
        """
        Calculate overall progress metrics
        
        Returns:
            Dict with progress statistics
        """
        if not self.session_data:
            return {
                'total_sessions': 0,
                'anxiety_reduction': 0,
                'avg_humane_score': 0,
                'double_loop_detected': False
            }
        
        total_sessions = len(self.session_data)
        
        # Calculate anxiety levels
        anxiety_levels = [self.estimate_anxiety_level(s) for s in self.session_data]
        
        # Anxiety reduction (initial vs latest)
        if len(anxiety_levels) >= 2:
            initial_anxiety = np.mean(anxiety_levels[:3])  # First 3 sessions
            latest_anxiety = np.mean(anxiety_levels[-3:])  # Last 3 sessions
            anxiety_reduction = ((initial_anxiety - latest_anxiety) / initial_anxiety * 100) if initial_anxiety > 0 else 0
        else:
            anxiety_reduction = 0
        
        # Average humane score
        humane_scores = [s['response']['humane_score'] for s in self.session_data]
        avg_humane_score = np.mean(humane_scores)
        
        # Detect double-loop learning
        # Indicators: variance in approach, questioning patterns, deeper reflection
        double_loop_detected = False
        if total_sessions >= 5:
            # Check for variance in humane scores (indicates trying different approaches)
            humane_variance = np.var(humane_scores)
            
            # Check for improvement trend
            first_half_avg = np.mean(humane_scores[:len(humane_scores)//2])
            second_half_avg = np.mean(humane_scores[len(humane_scores)//2:])
            improvement = second_half_avg > first_half_avg
            
            # Double-loop if: high variance + improvement
            if humane_variance > 50 and improvement:
                double_loop_detected = True
        
        return {
            'total_sessions': total_sessions,
            'anxiety_reduction': max(0, anxiety_reduction),
            'avg_humane_score': avg_humane_score,
            'double_loop_detected': double_loop_detected,
            'anxiety_levels': anxiety_levels,
            'humane_scores': humane_scores
        }
    
    def plot_anxiety_progress(self) -> plt.Figure:
        """
        Plot anxiety level over time
        
        Returns:
            Matplotlib figure
        """
        anxiety_levels = [self.estimate_anxiety_level(s) for s in self.session_data]
        sessions = list(range(1, len(anxiety_levels) + 1))
        
        fig, ax = plt.subplots(figsize=(10, 5))
        
        ax.plot(sessions, anxiety_levels, marker='o', linewidth=2, 
               color='#e74c3c', markersize=8, label='Anxiety Level')
        
        # Add trend line
        if len(sessions) >= 3:
            z = np.polyfit(sessions, anxiety_levels, 1)
            p = np.poly1d(z)
            ax.plot(sessions, p(sessions), "--", color='#95a5a6', 
                   linewidth=2, label='Trend', alpha=0.7)
        
        # Add zones
        ax.axhspan(0, 3, alpha=0.1, color='green', label='Low Anxiety')
        ax.axhspan(3, 7, alpha=0.1, color='yellow', label='Moderate Anxiety')
        ax.axhspan(7, 10, alpha=0.1, color='red', label='High Anxiety')
        
        ax.set_xlabel('Session Number', fontsize=12)
        ax.set_ylabel('Anxiety Level (0-10)', fontsize=12)
        ax.set_title('Anxiety Level Progress Over Sessions', fontsize=14, fontweight='bold')
        ax.legend(loc='best')
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 10)
        
        plt.tight_layout()
        return fig
    
    def plot_humane_trend(self) -> plt.Figure:
        """
        Plot humane score trend
        
        Returns:
            Matplotlib figure
        """
        humane_scores = [s['response']['humane_score'] for s in self.session_data]
        sessions = list(range(1, len(humane_scores) + 1))
        
        fig, ax = plt.subplots(figsize=(10, 5))
        
        ax.plot(sessions, humane_scores, marker='s', linewidth=2, 
               color='#2ecc71', markersize=8, label='Humane Score')
        
        # Add target line (80%)
        ax.axhline(y=80, color='#3498db', linestyle='--', linewidth=2, 
                  label='Target (80%)', alpha=0.7)
        
        # Add trend line
        if len(sessions) >= 3:
            z = np.polyfit(sessions, humane_scores, 1)
            p = np.poly1d(z)
            ax.plot(sessions, p(sessions), "--", color='#95a5a6', 
                   linewidth=2, label='Trend', alpha=0.7)
        
        ax.set_xlabel('Session Number', fontsize=12)
        ax.set_ylabel('Humane Score (%)', fontsize=12)
        ax.set_title('Humane Score Trend', fontsize=14, fontweight='bold')
        ax.legend(loc='best')
        ax.grid(True, alpha=0.3)
        ax.set_ylim(0, 100)
        
        plt.tight_layout()
        return fig
    
    def generate_progress_summary(self) -> str:
        """
        Generate text summary of progress
        
        Returns:
            String with formatted summary
        """
        metrics = self.calculate_progress()
        
        summary = f"""
        📊 **Progress Summary**
        
        Total Sessions: {metrics['total_sessions']}
        Anxiety Reduction: {metrics['anxiety_reduction']:.1f}%
        Average Humane Score: {metrics['avg_humane_score']:.1f}%
        Learning Type: {'Double-Loop (+15% boost)' if metrics['double_loop_detected'] else 'Single-Loop'}
        
        """
        
        # Add interpretation
        if metrics['anxiety_reduction'] > 25:
            summary += "✅ Excellent progress! You're exceeding the benchmark (25% reduction).\n"
        elif metrics['anxiety_reduction'] > 10:
            summary += "🟢 Good progress! You're on the right track.\n"
        else:
            summary += "🟡 Keep going! Progress takes time and consistency.\n"
        
        if metrics['double_loop_detected']:
            summary += "\n🌟 You're showing signs of deep reflection and questioning - this is double-loop learning, which can accelerate your progress!"
        
        return summary
