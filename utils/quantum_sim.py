"""
Quantum Simulator Module
Quantum-inspired simulation untuk personalisasi emotional uncertainty
"""

import numpy as np
import matplotlib.pyplot as plt
import networkx as nx
from typing import List, Tuple

class QuantumSimulator:
    """
    Quantum-inspired simulator untuk modeling emotional uncertainty
    Menggunakan entanglement concept untuk personalisasi
    """
    
    def __init__(self, entanglement_rate: float = 0.5):
        """
        Args:
            entanglement_rate: 0-1, tingkat uncertainty/variance emosi
                              0 = sangat stabil, 1 = sangat bervariasi
        """
        self.entanglement_rate = entanglement_rate
    
    def simulate_emotional_state(self, base_emotion: float = 0.5) -> Tuple[float, float]:
        """
        Simulate emotional state dengan quantum uncertainty
        
        Args:
            base_emotion: Base emotional state (0-1)
        
        Returns:
            (emotional_state, uncertainty)
        """
        # Apply quantum-like uncertainty
        uncertainty = self.entanglement_rate
        
        # Emotional state dengan noise berdasarkan entanglement
        noise = np.random.normal(0, uncertainty * 0.3)
        emotional_state = np.clip(base_emotion + noise, 0, 1)
        
        return emotional_state, uncertainty
    
    def calculate_entanglement_strength(self, session_count: int) -> List[float]:
        """
        Calculate entanglement strength antar sessions
        
        Args:
            session_count: Number of sessions
        
        Returns:
            List of entanglement strengths between consecutive sessions
        """
        strengths = []
        
        for i in range(session_count - 1):
            # Entanglement strength decreases with distance (temporal correlation)
            base_strength = self.entanglement_rate
            decay = np.exp(-0.1 * (i + 1))
            strength = base_strength * decay + np.random.normal(0, 0.1)
            strengths.append(np.clip(strength, 0, 1))
        
        return strengths
    
    def personalize_uncertainty(self, user_variance: float, session_feedback: List[float]) -> float:
        """
        Personalize uncertainty berdasarkan user data
        
        Args:
            user_variance: Variance dari user feedback ratings
            session_feedback: List of feedback ratings (1-5)
        
        Returns:
            Adjusted entanglement rate
        """
        # High variance in feedback -> higher uncertainty needed
        # Stable feedback -> lower uncertainty
        
        if not session_feedback:
            return self.entanglement_rate
        
        feedback_std = np.std(session_feedback)
        
        # Map feedback std (0-2) to entanglement adjustment (-0.2 to +0.2)
        adjustment = (feedback_std - 1) * 0.2
        
        new_entanglement = self.entanglement_rate + adjustment
        return np.clip(new_entanglement, 0, 1)
    
    def visualize_entanglement_network(self, session_count: int) -> plt.Figure:
        """
        Visualize entanglement network between sessions
        
        Args:
            session_count: Number of sessions to visualize
        
        Returns:
            Matplotlib figure with network graph
        """
        if session_count < 2:
            # Create simple placeholder
            fig, ax = plt.subplots(figsize=(8, 6))
            ax.text(0.5, 0.5, 'Need at least 2 sessions\nfor network visualization',
                   ha='center', va='center', fontsize=12)
            ax.axis('off')
            return fig
        
        # Create network graph
        G = nx.Graph()
        
        # Add nodes (sessions)
        for i in range(session_count):
            G.add_node(f"S{i+1}")
        
        # Add edges with entanglement strengths
        strengths = self.calculate_entanglement_strength(session_count)
        
        for i in range(session_count - 1):
            weight = strengths[i]
            G.add_edge(f"S{i+1}", f"S{i+2}", weight=weight)
        
        # Also add some cross-connections (quantum entanglement)
        if session_count >= 4:
            for i in range(0, session_count - 2, 2):
                cross_weight = self.entanglement_rate * 0.5 * np.random.random()
                G.add_edge(f"S{i+1}", f"S{i+3}", weight=cross_weight)
        
        # Visualize
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Layout
        pos = nx.spring_layout(G, k=1.5, iterations=50, seed=42)
        
        # Draw nodes
        node_sizes = [1000 + self.entanglement_rate * 500 for _ in range(session_count)]
        nx.draw_networkx_nodes(G, pos, node_size=node_sizes, 
                              node_color='#3498db', alpha=0.8, ax=ax)
        
        # Draw edges with varying thickness
        edges = G.edges()
        weights = [G[u][v]['weight'] for u, v in edges]
        
        nx.draw_networkx_edges(G, pos, width=[w * 5 for w in weights],
                              alpha=0.6, edge_color='#95a5a6', ax=ax)
        
        # Draw labels
        nx.draw_networkx_labels(G, pos, font_size=10, font_weight='bold', ax=ax)
        
        # Title and info
        ax.set_title(f'Emotional Uncertainty Network\nEntanglement Rate: {self.entanglement_rate:.2f}',
                    fontsize=14, fontweight='bold')
        
        # Add legend
        uncertainty_status = "Low (Stable)" if self.entanglement_rate < 0.3 else \
                           "Medium (Balanced)" if self.entanglement_rate < 0.7 else \
                           "High (Variable)"
        
        ax.text(0.02, 0.98, f'Uncertainty Level: {uncertainty_status}',
               transform=ax.transAxes, fontsize=10,
               verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        ax.axis('off')
        plt.tight_layout()
        
        return fig
    
    def get_stability_score(self) -> float:
        """
        Calculate emotional stability score (inverse of entanglement)
        
        Returns:
            Stability score (0-100)
        """
        stability = (1 - self.entanglement_rate) * 100
        return stability
    
    def get_interpretation(self) -> str:
        """
        Get interpretation of current entanglement state
        
        Returns:
            String with interpretation
        """
        if self.entanglement_rate < 0.3:
            return "🟢 Emotional state sangat stabil. Personalisasi akan minimal tetapi konsisten."
        elif self.entanglement_rate < 0.7:
            return "🟡 Emotional state seimbang. Personalisasi akan adaptif berdasarkan context."
        else:
            return "🔴 Emotional state sangat bervariasi. Personalisasi akan maksimal untuk mengakomodasi fluktuasi."
