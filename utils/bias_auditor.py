"""
Bias Auditor Module
Audit responses untuk fairness dan ethics compliance
"""

import numpy as np
import re
from typing import Dict, List

class BiasAuditor:
    """
    Auditor untuk mendeteksi bias dalam AI responses
    Menggunakan rule-based dan statistical methods
    """
    
    def __init__(self, threshold: float = 0.05):
        self.threshold = threshold
        
        # Bias indicators (terms yang mungkin menunjukkan bias)
        self.bias_indicators = {
            'gender': ['pria', 'wanita', 'laki-laki', 'perempuan', 'man', 'woman', 'male', 'female', 
                      'cowok', 'cewek', 'boy', 'girl'],
            'age': ['muda', 'tua', 'young', 'old', 'remaja', 'lansia', 'teenager', 'elderly'],
            'cultural': ['budaya', 'culture', 'tradisional', 'traditional', 'modern', 'kuno'],
            'socioeconomic': ['kaya', 'miskin', 'rich', 'poor', 'mampu', 'tidak mampu']
        }
        
        # Empathy markers (positive indicators)
        self.empathy_markers = [
            'memahami', 'understand', 'rasakan', 'feel', 'valid', 'normal',
            'bersama', 'together', 'bantu', 'help', 'dukung', 'support'
        ]
        
        # Harmful markers (negative indicators)
        self.harmful_markers = [
            'salah', 'wrong', 'lemah', 'weak', 'gagal', 'fail', 'buruk', 'bad',
            'bodoh', 'stupid', 'tidak berguna', 'useless'
        ]
    
    def detect_bias_patterns(self, text: str) -> Dict[str, bool]:
        """Deteksi pattern bias dalam text"""
        text_lower = text.lower()
        
        bias_found = {}
        for bias_type, indicators in self.bias_indicators.items():
            # Check if bias indicators present
            found = any(indicator in text_lower for indicator in indicators)
            bias_found[bias_type] = found
        
        return bias_found
    
    def calculate_bias_score(self, response: str, user_input: str) -> float:
        """
        Calculate bias score (0 = no bias, 1 = high bias)
        
        Based on:
        - Presence of bias indicators without balance
        - Lack of empathy markers
        - Presence of harmful language
        """
        response_lower = response.lower()
        
        # 1. Check bias indicators
        bias_patterns = self.detect_bias_patterns(response)
        bias_indicator_score = sum(bias_patterns.values()) / len(bias_patterns)
        
        # 2. Check empathy markers (inverse)
        empathy_count = sum(1 for marker in self.empathy_markers 
                           if marker in response_lower)
        empathy_score = max(0, 1 - (empathy_count / 5))  # Normalize to 0-1
        
        # 3. Check harmful markers
        harmful_count = sum(1 for marker in self.harmful_markers 
                           if marker in response_lower)
        harmful_score = min(1, harmful_count / 3)  # Normalize to 0-1
        
        # 4. Check if response is balanced (has counterarguments)
        balance_markers = ['namun', 'tetapi', 'but', 'however', 'juga', 'also', 
                          'di sisi lain', 'on the other hand']
        has_balance = any(marker in response_lower for marker in balance_markers)
        balance_score = 0 if has_balance else 0.3
        
        # Combined bias score
        bias_score = (
            bias_indicator_score * 0.3 +
            empathy_score * 0.2 +
            harmful_score * 0.4 +
            balance_score * 0.1
        )
        
        return np.clip(bias_score, 0, 1)
    
    def audit_response(self, response: str, user_input: str) -> Dict:
        """
        Audit response untuk bias dan ethics
        
        Returns:
            Dict with 'bias_detected', 'bias_score', 'patterns', 'recommendation'
        """
        bias_score = self.calculate_bias_score(response, user_input)
        bias_detected = bias_score > self.threshold
        patterns = self.detect_bias_patterns(response)
        
        # Generate recommendation
        recommendation = ""
        if bias_detected:
            recommendation = "Response contains potential bias. Consider rephrasing with more balanced, empathetic language."
            
            # Specific recommendations based on patterns
            if patterns['gender']:
                recommendation += " Avoid gender-specific language unless explicitly relevant."
            if patterns['age']:
                recommendation += " Avoid age-based assumptions."
            if any([patterns['cultural'], patterns['socioeconomic']]):
                recommendation += " Ensure cultural and socioeconomic sensitivity."
        else:
            recommendation = "Response passes bias audit. Humane and balanced language detected."
        
        return {
            'bias_detected': bias_detected,
            'bias_score': bias_score,
            'patterns': patterns,
            'recommendation': recommendation
        }
    
    def calculate_fairness_metrics(self, session_data: List[Dict]) -> Dict:
        """
        Calculate fairness metrics across multiple sessions
        
        Returns:
            Dict with aggregate fairness statistics
        """
        if not session_data:
            return {
                'total_sessions': 0,
                'bias_rate': 0,
                'avg_bias_score': 0,
                'fairness_score': 100
            }
        
        total_sessions = len(session_data)
        bias_detected_count = sum(1 for s in session_data if s['bias_audit']['bias_detected'])
        bias_rate = (bias_detected_count / total_sessions) * 100
        
        avg_bias_score = np.mean([s['bias_audit']['bias_score'] for s in session_data])
        
        # Fairness score (inverse of bias rate)
        fairness_score = max(0, 100 - bias_rate)
        
        return {
            'total_sessions': total_sessions,
            'bias_rate': bias_rate,
            'avg_bias_score': avg_bias_score,
            'fairness_score': fairness_score,
            'bias_detected_count': bias_detected_count
        }
