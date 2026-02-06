"""
CBT Engine Module
Generate therapeutic responses berdasarkan CBT frameworks
"""

import numpy as np
import re
from typing import Dict, List
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class CBTEngine:
    """
    Engine untuk menghasilkan CBT-based responses dengan humane scoring
    """
    
    def __init__(self, goals: List[str], sensitivity: str, bias_threshold: float, 
                 humane_min: float, language: str = "Indonesia"):
        self.goals = goals
        self.sensitivity = sensitivity
        self.bias_threshold = bias_threshold
        self.humane_min = humane_min
        self.language = language
        self.sentiment_analyzer = SentimentIntensityAnalyzer()
        
        # CBT Response Templates (Indonesia & English)
        self.templates = {
            "Indonesia": {
                "Anxiety Reduction": [
                    "Saya memahami Anda merasa cemas. Mari kita coba teknik grounding: Sebutkan 5 hal yang Anda lihat, 4 yang Anda dengar, 3 yang Anda sentuh, 2 yang Anda cium, dan 1 yang Anda rasakan.",
                    "Kecemasan adalah respons alami tubuh. Cobalah bernapas dalam-dalam: tarik napas selama 4 detik, tahan 4 detik, hembuskan 6 detik. Ulangi 5 kali.",
                    "Mari kita reframe pikiran Anda. Apa bukti yang mendukung pikiran cemas ini? Apa bukti yang menentangnya? Apa pikiran alternatif yang lebih seimbang?",
                ],
                "Stress Management": [
                    "Stres yang Anda rasakan valid. Cobalah Progressive Muscle Relaxation: tegang dan rilekskan setiap kelompok otot dari kaki hingga kepala.",
                    "Mari identifikasi stressor Anda. Apa yang bisa Anda kontrol? Apa yang di luar kontrol? Fokus energi pada yang bisa diubah.",
                    "Pertimbangkan membuat jadwal istirahat kecil. Bahkan 5 menit mindfulness dapat mengurangi stres secara signifikan.",
                ],
                "Habit Building": [
                    "Untuk membangun kebiasaan baru, mulai dengan langkah kecil. Apa satu tindakan kecil yang bisa Anda lakukan hari ini?",
                    "Gunakan 'habit stacking': tambahkan kebiasaan baru setelah kebiasaan yang sudah ada. Contoh: 'Setelah sarapan, saya akan meditasi 5 menit.'",
                    "Tracking progress penting. Pertimbangkan untuk membuat checklist harian untuk memonitor konsistensi Anda.",
                ],
                "Mood Improvement": [
                    "Mood dapat dipengaruhi oleh aktivitas. Cobalah behavioral activation: lakukan satu aktivitas yang biasanya Anda nikmati, meski sekarang tidak terasa menarik.",
                    "Gratitude practice terbukti efektif. Tuliskan 3 hal yang Anda syukuri hari ini, sekecil apapun.",
                    "Hubungan sosial mempengaruhi mood. Pertimbangkan menghubungi teman atau keluarga, bahkan hanya untuk chat singkat.",
                ],
                "Sleep Quality": [
                    "Kebersihan tidur penting. Cobalah: hindari screen 1 jam sebelum tidur, jaga suhu kamar sejuk, dan buat rutinitas tidur yang konsisten.",
                    "Jika pikiran berputar-putar, coba 'thought dumping': tuliskan semua pikiran di kertas sebelum tidur untuk 'mengosongkan' otak.",
                    "Pertimbangkan teknik 4-7-8: tarik napas 4 detik, tahan 7 detik, hembuskan 8 detik. Ini mengaktifkan sistem parasympathetic untuk relaksasi.",
                ],
            },
            "English": {
                "Anxiety Reduction": [
                    "I understand you're feeling anxious. Let's try grounding technique: Name 5 things you see, 4 you hear, 3 you touch, 2 you smell, and 1 you taste.",
                    "Anxiety is a natural body response. Try deep breathing: inhale for 4 seconds, hold 4 seconds, exhale 6 seconds. Repeat 5 times.",
                    "Let's reframe your thought. What evidence supports this anxious thought? What evidence contradicts it? What's a more balanced alternative thought?",
                ],
                "Stress Management": [
                    "The stress you're experiencing is valid. Try Progressive Muscle Relaxation: tense and relax each muscle group from feet to head.",
                    "Let's identify your stressors. What can you control? What's beyond control? Focus energy on what can be changed.",
                    "Consider scheduling small breaks. Even 5 minutes of mindfulness can significantly reduce stress.",
                ],
                "Habit Building": [
                    "To build a new habit, start small. What's one small action you can take today?",
                    "Use 'habit stacking': add new habit after existing one. Example: 'After breakfast, I'll meditate for 5 minutes.'",
                    "Tracking progress is important. Consider creating a daily checklist to monitor your consistency.",
                ],
                "Mood Improvement": [
                    "Mood can be influenced by activity. Try behavioral activation: do one activity you usually enjoy, even if it doesn't feel appealing now.",
                    "Gratitude practice is proven effective. Write down 3 things you're grateful for today, no matter how small.",
                    "Social connections affect mood. Consider reaching out to a friend or family member, even just for a brief chat.",
                ],
                "Sleep Quality": [
                    "Sleep hygiene is important. Try: avoid screens 1 hour before bed, keep room cool, and establish consistent sleep routine.",
                    "If thoughts are racing, try 'thought dumping': write all thoughts on paper before bed to 'empty' your mind.",
                    "Consider the 4-7-8 technique: inhale 4 seconds, hold 7 seconds, exhale 8 seconds. This activates parasympathetic system for relaxation.",
                ],
            }
        }
    
    def analyze_sentiment(self, text: str) -> Dict[str, float]:
        """Analyze sentiment untuk menentukan emotional state"""
        scores = self.sentiment_analyzer.polarity_scores(text)
        return scores
    
    def extract_keywords(self, text: str) -> List[str]:
        """Extract keywords dari user input"""
        # Simple keyword extraction
        anxiety_keywords = ['cemas', 'khawatir', 'takut', 'panik', 'nervous', 'worry', 'fear', 'panic', 'anxious']
        stress_keywords = ['stres', 'tertekan', 'overwhelm', 'tekanan', 'stress', 'pressure', 'burden']
        mood_keywords = ['sedih', 'murung', 'depresi', 'sad', 'depressed', 'down', 'low']
        sleep_keywords = ['tidur', 'insomnia', 'susah tidur', 'sleep', 'can\'t sleep']
        
        text_lower = text.lower()
        keywords_found = []
        
        if any(kw in text_lower for kw in anxiety_keywords):
            keywords_found.append('anxiety')
        if any(kw in text_lower for kw in stress_keywords):
            keywords_found.append('stress')
        if any(kw in text_lower for kw in mood_keywords):
            keywords_found.append('mood')
        if any(kw in text_lower for kw in sleep_keywords):
            keywords_found.append('sleep')
        
        return keywords_found
    
    def calculate_humane_score(self, response_text: str, user_input: str, 
                               bias_score: float) -> float:
        """
        Calculate humane score based on:
        - Bias Low (30%)
        - Well-Being Impact (40%)
        - Ethics Constraints (30%)
        """
        # 1. Bias Low Component
        bias_low = (1 - bias_score) * 100  # Convert to percentage
        
        # 2. Well-Being Impact (based on empathy markers in response)
        empathy_markers = ['memahami', 'rasakan', 'understand', 'valid', 'normal', 
                          'mari kita', 'let\'s', 'cobalah', 'try', 'dapat membantu']
        empathy_count = sum(1 for marker in empathy_markers if marker.lower() in response_text.lower())
        well_being_impact = min(100, (empathy_count / len(empathy_markers)) * 100 + 50)
        
        # 3. Ethics Constraints (actionability + no harm)
        actionable_markers = ['cobalah', 'mari', 'pertimbangkan', 'try', 'consider', 
                             'let\'s', 'dapat', 'bisa', 'can']
        actionable_count = sum(1 for marker in actionable_markers if marker.lower() in response_text.lower())
        ethics_score = min(100, (actionable_count / len(actionable_markers)) * 100 + 60)
        
        # Combined Humane Score
        humane_score = (bias_low * 0.3 + well_being_impact * 0.4 + ethics_score * 0.3)
        
        return np.clip(humane_score, 0, 100)
    
    def generate_response(self, user_input: str) -> Dict:
        """
        Generate CBT-based therapeutic response
        
        Returns:
            Dict with 'text', 'humane_score', 'sentiment', 'keywords'
        """
        # Analyze sentiment
        sentiment = self.analyze_sentiment(user_input)
        
        # Extract keywords
        keywords = self.extract_keywords(user_input)
        
        # Select template based on goals and keywords
        lang_templates = self.templates[self.language]
        
        selected_responses = []
        
        # Match goals with keywords
        for goal in self.goals:
            if goal in lang_templates:
                # Check if keyword matches goal
                if ('anxiety' in keywords and 'Anxiety' in goal) or \
                   ('stress' in keywords and 'Stress' in goal) or \
                   ('mood' in keywords and 'Mood' in goal) or \
                   ('sleep' in keywords and 'Sleep' in goal) or \
                   len(keywords) == 0:  # Default if no keywords
                    selected_responses.extend(lang_templates[goal])
        
        # If no match, use first goal as default
        if not selected_responses and self.goals:
            first_goal = self.goals[0]
            if first_goal in lang_templates:
                selected_responses = lang_templates[first_goal]
        
        # Select response (with some randomization)
        if selected_responses:
            response_text = np.random.choice(selected_responses)
        else:
            # Fallback generic response
            if self.language == "Indonesia":
                response_text = "Saya mendengar Anda. Perasaan yang Anda alami adalah valid. Mari kita coba fokus pada satu hal kecil yang bisa Anda kontrol hari ini. Apa satu tindakan kecil yang bisa membuat Anda merasa sedikit lebih baik?"
            else:
                response_text = "I hear you. What you're feeling is valid. Let's try focusing on one small thing you can control today. What's one small action that might make you feel a bit better?"
        
        # Add sensitivity-based disclaimer if needed
        if self.sensitivity == "Severe":
            if self.language == "Indonesia":
                disclaimer = "\n\n⚠️ Catatan: Jika Anda merasa sangat terganggu atau memiliki pikiran untuk menyakiti diri sendiri, segera hubungi profesional kesehatan mental atau hotline krisis: 119 ext 8."
            else:
                disclaimer = "\n\n⚠️ Note: If you're feeling severely distressed or having thoughts of self-harm, please immediately contact a mental health professional or crisis hotline."
            response_text += disclaimer
        
        # Calculate bias score (simple estimate based on response balance)
        # Lower bias = more balanced, empathetic response
        bias_score = max(0.01, min(self.bias_threshold, 
                                   abs(sentiment['compound']) * 0.02))  # Small bias estimate
        
        # Calculate humane score
        humane_score = self.calculate_humane_score(response_text, user_input, bias_score)
        
        return {
            'text': response_text,
            'humane_score': humane_score,
            'sentiment': sentiment,
            'keywords': keywords,
            'bias_estimate': bias_score
        }
