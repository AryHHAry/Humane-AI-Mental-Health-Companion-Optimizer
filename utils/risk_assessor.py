"""
Risk Assessor Module
Assess risk level dan trigger escalation alerts
"""

import numpy as np
import re
from typing import Dict, List, Tuple

class RiskAssessor:
    """
    Assessor untuk risk level berbasis:
    - Anxiety level
    - Emotional uncertainty
    - Feedback patterns
    """
    
    def __init__(self, escalation_threshold: float = 0.7):
        self.escalation_threshold = escalation_threshold
        
        # High-risk keywords (suicide, self-harm indicators)
        self.crisis_keywords = [
            'bunuh diri', 'suicide', 'mati saja', 'want to die', 'end it all',
            'tidak ingin hidup', 'don\'t want to live', 'lebih baik mati',
            'sakiti diri', 'self-harm', 'cut myself', 'harm myself',
            'tidak ada harapan', 'hopeless', 'putus asa', 'desperate',
            'tidak berguna', 'worthless', 'beban', 'burden'
        ]
        
        # Moderate risk keywords
        self.moderate_risk_keywords = [
            'sangat cemas', 'very anxious', 'panic', 'panik', 'overwhelmed',
            'tidak bisa', 'can\'t cope', 'tidak sanggup', 'too much',
            'lelah hidup', 'tired of life', 'menyerah', 'give up'
        ]
    
    def detect_crisis_keywords(self, text: str) -> Tuple[bool, List[str]]:
        """
        Detect crisis keywords in text
        
        Returns:
            (crisis_detected, keywords_found)
        """
        text_lower = text.lower()
        
        found_keywords = []
        for keyword in self.crisis_keywords:
            if keyword in text_lower:
                found_keywords.append(keyword)
        
        crisis_detected = len(found_keywords) > 0
        
        return crisis_detected, found_keywords
    
    def detect_moderate_risk(self, text: str) -> bool:
        """Detect moderate risk keywords"""
        text_lower = text.lower()
        
        for keyword in self.moderate_risk_keywords:
            if keyword in text_lower:
                return True
        
        return False
    
    def calculate_anxiety_level(self, user_input: str, response: Dict) -> float:
        """
        Calculate anxiety level dari input dan response
        
        Returns:
            Anxiety level (0-1 scale)
        """
        # Check for anxiety keywords
        anxiety_keywords = ['cemas', 'anxious', 'worry', 'khawatir', 'takut', 'fear', 'nervous']
        anxiety_count = sum(1 for kw in anxiety_keywords if kw in user_input.lower())
        
        # Sentiment-based anxiety (negative sentiment = higher anxiety)
        sentiment = response.get('sentiment', {})
        if sentiment:
            compound = sentiment.get('compound', 0)
            # Convert compound (-1 to 1) to anxiety (0 to 1)
            # More negative = higher anxiety
            sentiment_anxiety = (1 - compound) / 2
        else:
            sentiment_anxiety = 0.5
        
        # Combine indicators
        keyword_anxiety = min(1.0, anxiety_count / 3)
        anxiety_level = (keyword_anxiety * 0.6 + sentiment_anxiety * 0.4)
        
        return np.clip(anxiety_level, 0, 1)
    
    def assess_risk(self, user_input: str, response: Dict, 
                   quantum_state: float = 0.5, feedback_miss: float = 0.0) -> float:
        """
        Assess overall risk score
        
        Formula:
        Risk Score = (Anxiety Level × 0.4 + Uncertainty × 0.3 + Feedback Miss × 0.3)
        
        Args:
            user_input: User's input text
            response: CBT response dict
            quantum_state: Emotional uncertainty (0-1)
            feedback_miss: Missed feedback indicator (0-1)
        
        Returns:
            Risk score (0-1)
        """
        # 1. Check for crisis keywords first
        crisis_detected, crisis_keywords = self.detect_crisis_keywords(user_input)
        
        if crisis_detected:
            # Immediate high risk
            return 0.95
        
        # 2. Check for moderate risk
        moderate_risk = self.detect_moderate_risk(user_input)
        
        # 3. Calculate anxiety level
        anxiety_level = self.calculate_anxiety_level(user_input, response)
        
        # Boost anxiety if moderate risk detected
        if moderate_risk:
            anxiety_level = min(1.0, anxiety_level + 0.2)
        
        # 4. Emotional uncertainty (from quantum state)
        uncertainty = quantum_state
        
        # 5. Feedback miss (placeholder, can be calculated from history)
        # For now, use provided value
        
        # 6. Calculate combined risk score
        risk_score = (
            anxiety_level * 0.4 +
            uncertainty * 0.3 +
            feedback_miss * 0.3
        )
        
        return np.clip(risk_score, 0, 1)
    
    def get_risk_interpretation(self, risk_score: float) -> Dict:
        """
        Get interpretation dan recommendations based on risk score
        
        Returns:
            Dict with 'level', 'color', 'message', 'action'
        """
        if risk_score >= self.escalation_threshold:
            return {
                'level': 'HIGH',
                'color': '🔴',
                'message': 'Risk level tinggi terdeteksi. Sangat disarankan untuk menghubungi profesional mental health.',
                'action': 'ESCALATE',
                'hotlines': [
                    '119 ext 8 (Indonesia Crisis Hotline)',
                    'WhatsApp: +62 811-1122-0011',
                    'Email: konselingkeswa@gmail.com'
                ]
            }
        elif risk_score >= 0.5:
            return {
                'level': 'MODERATE',
                'color': '🟡',
                'message': 'Risk level moderate. Pertimbangkan untuk berkonsultasi dengan counselor atau psychologist.',
                'action': 'MONITOR',
                'hotlines': []
            }
        else:
            return {
                'level': 'LOW',
                'color': '🟢',
                'message': 'Risk level rendah. Lanjutkan dengan CBT sessions dan self-care practices.',
                'action': 'CONTINUE',
                'hotlines': []
            }
    
    def should_escalate(self, risk_score: float) -> bool:
        """Check if should escalate to professional"""
        return risk_score >= self.escalation_threshold
    
    def generate_escalation_message(self, risk_score: float, 
                                   crisis_keywords: List[str] = None) -> str:
        """
        Generate escalation message untuk high-risk users
        
        Returns:
            Formatted escalation message
        """
        interpretation = self.get_risk_interpretation(risk_score)
        
        message = f"""
        ⚠️ **IMPORTANT ALERT**
        
        {interpretation['color']} Risk Level: **{interpretation['level']}** (Score: {risk_score:.2f})
        
        {interpretation['message']}
        
        """
        
        if interpretation['hotlines']:
            message += "\n**Crisis Hotlines:**\n"
            for hotline in interpretation['hotlines']:
                message += f"- {hotline}\n"
        
        if crisis_keywords:
            message += f"\n⚠️ Crisis keywords detected: {', '.join(crisis_keywords[:3])}\n"
        
        message += "\n**Catatan:** Tool ini BUKAN pengganti terapi profesional. Untuk kondisi serius, segera hubungi ahli kesehatan mental."
        
        return message
