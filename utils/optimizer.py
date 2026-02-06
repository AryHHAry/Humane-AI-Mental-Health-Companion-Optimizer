"""
Session Optimizer Module
Optimize session configuration untuk maximize well-being
"""

import numpy as np
from typing import Dict, List
from pulp import LpMaximize, LpProblem, LpVariable, lpSum, value

class SessionOptimizer:
    """
    Optimizer untuk menemukan konfigurasi session optimal
    Menggunakan linear programming (PuLP)
    """
    
    def __init__(self, goals: List[str], sensitivity: str, quantum_state: float,
                 humane_min: float = 80, risk_threshold: float = 0.7):
        self.goals = goals
        self.sensitivity = sensitivity
        self.quantum_state = quantum_state
        self.humane_min = humane_min
        self.risk_threshold = risk_threshold
        
        # Session duration mapping (in minutes)
        self.duration_map = {
            "Short (15 min)": 15,
            "Medium (30 min)": 30,
            "Long (60 min)": 60
        }
    
    def estimate_session_impact(self, goal: str, duration_minutes: int, 
                               sensitivity: str) -> Dict[str, float]:
        """
        Estimate impact of session configuration
        
        Returns:
            Dict with 'anxiety_reduction', 'humane_score', 'risk_change'
        """
        # Base impacts by goal
        goal_impacts = {
            "Anxiety Reduction": {'anxiety': 0.08, 'humane': 5, 'risk': -0.05},
            "Stress Management": {'anxiety': 0.06, 'humane': 4, 'risk': -0.04},
            "Habit Building": {'anxiety': 0.03, 'humane': 3, 'risk': -0.02},
            "Mood Improvement": {'anxiety': 0.05, 'humane': 4, 'risk': -0.03},
            "Sleep Quality": {'anxiety': 0.04, 'humane': 3, 'risk': -0.03}
        }
        
        # Get base impact
        base_impact = goal_impacts.get(goal, {'anxiety': 0.03, 'humane': 2, 'risk': -0.02})
        
        # Scale by duration (longer = more impact, but diminishing returns)
        duration_factor = np.log(duration_minutes + 1) / np.log(61)  # Normalize to 0-1
        
        # Sensitivity adjustment
        sensitivity_factors = {
            "Mild": 1.0,
            "Moderate": 0.9,  # Slightly lower impact due to caution
            "Severe": 0.8     # More careful approach
        }
        sensitivity_factor = sensitivity_factors.get(sensitivity, 0.9)
        
        # Calculate adjusted impacts
        anxiety_reduction = base_impact['anxiety'] * duration_factor * sensitivity_factor
        humane_score = base_impact['humane'] * duration_factor * sensitivity_factor
        risk_change = base_impact['risk'] * duration_factor
        
        return {
            'anxiety_reduction': anxiety_reduction,
            'humane_score': humane_score,
            'risk_change': risk_change
        }
    
    def optimize_single_session(self) -> Dict:
        """
        Optimize single session configuration
        
        Returns:
            Dict with optimal configuration
        """
        # Create LP problem
        prob = LpProblem("Session_Optimization", LpMaximize)
        
        # Decision variables: session duration for each goal
        durations = ["Short (15 min)", "Medium (30 min)", "Long (60 min)"]
        session_vars = {}
        
        for goal in self.goals:
            for duration in durations:
                var_name = f"{goal}_{duration}"
                session_vars[var_name] = LpVariable(var_name, lowBound=0, upBound=1, cat='Binary')
        
        # Objective: Maximize well-being (combination of anxiety reduction and humane score)
        objective = []
        
        for goal in self.goals:
            for duration in durations:
                var_name = f"{goal}_{duration}"
                duration_min = self.duration_map[duration]
                
                impact = self.estimate_session_impact(goal, duration_min, self.sensitivity)
                
                # Well-being score = anxiety reduction + humane score (weighted)
                well_being = impact['anxiety_reduction'] * 50 + impact['humane_score']
                
                objective.append(well_being * session_vars[var_name])
        
        prob += lpSum(objective)
        
        # Constraints
        # 1. Select exactly one configuration per goal
        for goal in self.goals:
            prob += lpSum([session_vars[f"{goal}_{duration}"] for duration in durations]) == 1
        
        # 2. Total session time <= 60 minutes
        total_time = []
        for goal in self.goals:
            for duration in durations:
                var_name = f"{goal}_{duration}"
                duration_min = self.duration_map[duration]
                total_time.append(duration_min * session_vars[var_name])
        
        prob += lpSum(total_time) <= 60
        
        # Solve
        prob.solve()
        
        # Extract solution
        selected_config = {}
        total_anxiety_reduction = 0
        total_humane_boost = 0
        total_time_minutes = 0
        
        for goal in self.goals:
            for duration in durations:
                var_name = f"{goal}_{duration}"
                if value(session_vars[var_name]) == 1:
                    selected_config[goal] = duration
                    duration_min = self.duration_map[duration]
                    impact = self.estimate_session_impact(goal, duration_min, self.sensitivity)
                    
                    total_anxiety_reduction += impact['anxiety_reduction']
                    total_humane_boost += impact['humane_score']
                    total_time_minutes += duration_min
        
        return {
            'configuration': selected_config,
            'total_anxiety_reduction': total_anxiety_reduction * 100,  # Percentage
            'total_humane_boost': total_humane_boost,
            'total_time_minutes': total_time_minutes,
            'well_being_score': value(prob.objective)
        }
    
    def simulate_multi_session(self, num_sessions: int = 5) -> Dict:
        """
        Simulate multiple sessions dan project hasil
        
        Args:
            num_sessions: Number of sessions to simulate
        
        Returns:
            Dict with simulation results
        """
        # Initial state
        initial_anxiety = 7.0  # Baseline anxiety (0-10)
        initial_humane = 70.0  # Baseline humane score
        initial_risk = 0.5     # Baseline risk
        
        # Track progress
        anxiety_levels = [initial_anxiety]
        humane_scores = [initial_humane]
        risk_scores = [initial_risk]
        
        current_anxiety = initial_anxiety
        current_humane = initial_humane
        current_risk = initial_risk
        
        # Simulate sessions
        session_projections = []
        
        for session_num in range(num_sessions):
            # Get optimal config for current session
            optimal = self.optimize_single_session()
            
            # Apply impacts
            anxiety_reduction_pct = optimal['total_anxiety_reduction']
            humane_boost = optimal['total_humane_boost']
            
            # Update states
            current_anxiety = current_anxiety * (1 - anxiety_reduction_pct / 100)
            current_anxiety = max(0, current_anxiety)  # Can't go below 0
            
            current_humane = min(100, current_humane + humane_boost)
            
            # Risk decreases as anxiety decreases
            current_risk = (current_anxiety / 10) * 0.7 + self.quantum_state * 0.3
            
            # Add some noise for realism
            current_anxiety += np.random.normal(0, 0.2)
            current_humane += np.random.normal(0, 2)
            current_risk += np.random.normal(0, 0.05)
            
            # Clip values
            current_anxiety = np.clip(current_anxiety, 0, 10)
            current_humane = np.clip(current_humane, 0, 100)
            current_risk = np.clip(current_risk, 0, 1)
            
            # Store
            anxiety_levels.append(current_anxiety)
            humane_scores.append(current_humane)
            risk_scores.append(current_risk)
            
            session_projections.append({
                'session_num': session_num + 1,
                'anxiety_level': current_anxiety,
                'humane_score': current_humane,
                'risk_score': current_risk,
                'configuration': optimal['configuration']
            })
        
        # Calculate overall metrics
        final_anxiety_reduction = ((initial_anxiety - current_anxiety) / initial_anxiety * 100) if initial_anxiety > 0 else 0
        avg_humane_score = np.mean(humane_scores[1:])  # Exclude initial
        avg_risk = np.mean(risk_scores[1:])
        
        # Calculate confidence interval (based on quantum uncertainty)
        confidence_interval = self.quantum_state * 10  # ±10% max
        
        # Total time investment
        total_time_hours = (optimal['total_time_minutes'] * num_sessions) / 60
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            final_anxiety_reduction,
            avg_humane_score,
            avg_risk,
            num_sessions
        )
        
        return {
            'anxiety_reduction': final_anxiety_reduction,
            'confidence_interval': confidence_interval,
            'avg_humane_score': avg_humane_score,
            'avg_risk': avg_risk,
            'total_time_hours': total_time_hours,
            'session_projections': session_projections,
            'recommendations': recommendations
        }
    
    def _generate_recommendations(self, anxiety_reduction: float, 
                                 humane_score: float, risk: float,
                                 sessions: int) -> List[str]:
        """Generate actionable recommendations"""
        recommendations = []
        
        # Based on anxiety reduction
        if anxiety_reduction < 15:
            recommendations.append(
                "Consider increasing session frequency or duration to achieve better anxiety reduction (target: 25%)"
            )
        elif anxiety_reduction >= 25:
            recommendations.append(
                f"Excellent progress! You're meeting/exceeding the benchmark (25% reduction). Continue current approach."
            )
        
        # Based on humane score
        if humane_score < self.humane_min:
            recommendations.append(
                f"Focus on techniques that boost humane score to meet {self.humane_min}% threshold"
            )
        else:
            recommendations.append(
                f"Humane score is excellent ({humane_score:.1f}%). Maintain empathetic approach."
            )
        
        # Based on risk
        if risk >= self.risk_threshold:
            recommendations.append(
                "⚠️ Risk level still high. Consider professional consultation alongside CBT sessions."
            )
        elif risk < 0.3:
            recommendations.append(
                "Risk level is low. Great progress! Consider maintaining current routine."
            )
        
        # Based on quantum state
        if self.quantum_state > 0.6:
            recommendations.append(
                "High emotional variability detected. Consider stability-focused techniques (grounding, routine)"
            )
        
        # Session-based
        if sessions < 5:
            recommendations.append(
                "Continue for at least 5 sessions to see meaningful progress patterns"
            )
        
        return recommendations
