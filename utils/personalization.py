"""
Personalization Engine Module
Adaptive learning berdasarkan user feedback dan profile
"""

import numpy as np
from typing import Dict, List, Optional

class PersonalizationEngine:
    """
    Engine untuk personalisasi response berdasarkan:
    - User profile (age, goals, history)
    - Feedback ratings
    - Double-loop learning
    """
    
    def __init__(self):
        self.user_profiles = {}
        self.learning_history = {}
    
    def create_user_profile(self, user_id: str, age: Optional[int] = None,
                           goals: List[str] = None, preferences: Dict = None) -> Dict:
        """Create or update user profile"""
        profile = {
            'user_id': user_id,
            'age': age,
            'goals': goals if goals else [],
            'preferences': preferences if preferences else {},
            'session_count': 0,
            'feedback_ratings': [],
            'learning_type': 'single-loop',  # Default
            'adaptation_level': 0.0  # 0-1 scale
        }
        
        self.user_profiles[user_id] = profile
        return profile
    
    def update_from_feedback(self, user_id: str, feedback_rating: float,
                            session_data: Dict) -> Dict:
        """
        Update personalization based on feedback
        
        Args:
            user_id: User identifier
            feedback_rating: Rating 1-5 scale
            session_data: Session information
        
        Returns:
            Updated profile with learning insights
        """
        if user_id not in self.user_profiles:
            self.create_user_profile(user_id)
        
        profile = self.user_profiles[user_id]
        
        # Add feedback
        profile['feedback_ratings'].append(feedback_rating)
        profile['session_count'] += 1
        
        # Calculate adaptation level based on feedback trend
        if len(profile['feedback_ratings']) >= 3:
            recent_ratings = profile['feedback_ratings'][-3:]
            avg_recent = np.mean(recent_ratings)
            
            # Adaptation increases with positive feedback
            if avg_recent >= 4.0:
                profile['adaptation_level'] = min(1.0, profile['adaptation_level'] + 0.15)
            elif avg_recent >= 3.0:
                profile['adaptation_level'] = min(1.0, profile['adaptation_level'] + 0.05)
            else:
                profile['adaptation_level'] = max(0.0, profile['adaptation_level'] - 0.1)
        
        # Detect double-loop learning
        # Double-loop: User questions assumptions, seeks deeper understanding
        if len(profile['feedback_ratings']) >= 2:
            # Check if feedback shows variance (indicates reflection/questioning)
            variance = np.var(profile['feedback_ratings'][-5:]) if len(profile['feedback_ratings']) >= 5 else 0
            
            # High variance + improving trend = double-loop
            if variance > 0.5 and np.mean(profile['feedback_ratings'][-3:]) > np.mean(profile['feedback_ratings'][:3]):
                profile['learning_type'] = 'double-loop'
            else:
                profile['learning_type'] = 'single-loop'
        
        return profile
    
    def get_personalized_parameters(self, user_id: str) -> Dict:
        """
        Get personalized parameters for response generation
        
        Returns:
            Dict with recommended parameters based on user profile
        """
        if user_id not in self.user_profiles:
            # Default parameters
            return {
                'empathy_level': 0.7,
                'detail_level': 0.5,
                'challenge_level': 0.3,
                'adaptation_boost': 0.0
            }
        
        profile = self.user_profiles[user_id]
        
        # Empathy level based on feedback
        avg_rating = np.mean(profile['feedback_ratings']) if profile['feedback_ratings'] else 3.0
        empathy_level = 0.5 + (avg_rating / 10)  # Scale 0.5-1.0
        
        # Detail level based on session count (more sessions = more concise)
        detail_level = max(0.3, 1.0 - (profile['session_count'] * 0.05))
        
        # Challenge level based on adaptation (higher adaptation = more challenging)
        challenge_level = profile['adaptation_level']
        
        # Adaptation boost for double-loop learners
        adaptation_boost = 0.15 if profile['learning_type'] == 'double-loop' else 0.0
        
        return {
            'empathy_level': empathy_level,
            'detail_level': detail_level,
            'challenge_level': challenge_level,
            'adaptation_boost': adaptation_boost,
            'learning_type': profile['learning_type']
        }
    
    def integrate_external_data(self, user_id: str, external_data: Dict) -> Dict:
        """
        Integrate external data (e.g., wearables, calendar)
        
        Args:
            user_id: User identifier
            external_data: Dict with external data sources
                - 'wearables': {'heart_rate': ..., 'sleep': ...}
                - 'calendar': {'upcoming_events': ...}
        
        Returns:
            Enriched profile
        """
        if user_id not in self.user_profiles:
            self.create_user_profile(user_id)
        
        profile = self.user_profiles[user_id]
        
        # Process wearables data
        if 'wearables' in external_data:
            wearable_data = external_data['wearables']
            
            # Heart rate variability -> stress indicator
            if 'heart_rate' in wearable_data:
                hr = wearable_data['heart_rate']
                if hr > 90:
                    profile['preferences']['stress_indicator'] = 'high'
                elif hr < 60:
                    profile['preferences']['stress_indicator'] = 'low'
                else:
                    profile['preferences']['stress_indicator'] = 'normal'
            
            # Sleep quality -> mood indicator
            if 'sleep' in wearable_data:
                sleep_hours = wearable_data['sleep']
                if sleep_hours < 6:
                    profile['preferences']['sleep_quality'] = 'poor'
                elif sleep_hours >= 7:
                    profile['preferences']['sleep_quality'] = 'good'
                else:
                    profile['preferences']['sleep_quality'] = 'fair'
        
        # Process calendar data
        if 'calendar' in external_data:
            calendar_data = external_data['calendar']
            if 'upcoming_events' in calendar_data:
                event_count = len(calendar_data['upcoming_events'])
                profile['preferences']['schedule_load'] = 'high' if event_count > 5 else 'normal'
        
        return profile
    
    def recommend_session_adjustments(self, user_id: str) -> List[str]:
        """
        Recommend adjustments based on personalization data
        
        Returns:
            List of recommendations
        """
        if user_id not in self.user_profiles:
            return ["Start your first session to get personalized recommendations."]
        
        profile = self.user_profiles[user_id]
        recommendations = []
        
        # Based on feedback trend
        if profile['feedback_ratings']:
            avg_rating = np.mean(profile['feedback_ratings'])
            
            if avg_rating < 3.0:
                recommendations.append(
                    "Consider adjusting sensitivity level or trying different CBT approaches."
                )
            elif avg_rating >= 4.5:
                recommendations.append(
                    "Great progress! Consider exploring more advanced techniques or increasing challenge level."
                )
        
        # Based on learning type
        if profile['learning_type'] == 'double-loop':
            recommendations.append(
                "You're showing deep reflection (double-loop learning). This can boost progress by 15%!"
            )
        
        # Based on adaptation level
        if profile['adaptation_level'] > 0.7:
            recommendations.append(
                "High adaptation detected. Consider setting new, more ambitious goals."
            )
        elif profile['adaptation_level'] < 0.3:
            recommendations.append(
                "Take your time with current techniques. Consistency is more important than speed."
            )
        
        # Based on session count
        if profile['session_count'] >= 10:
            recommendations.append(
                "You've completed 10+ sessions! Review your progress tracker to see your growth."
            )
        
        return recommendations if recommendations else ["Continue your current approach. You're doing well!"]
