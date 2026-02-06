"""
Export Handler Module
Handle export ke PDF, Excel, CSV
"""

import pandas as pd
import numpy as np
from fpdf import FPDF
from typing import List, Dict
import io
import datetime

class ExportHandler:
    """
    Handler untuk export data ke berbagai format
    """
    
    def __init__(self):
        pass
    
    def export_sessions_to_excel(self, session_data: List[Dict]) -> io.BytesIO:
        """
        Export session data ke Excel
        
        Returns:
            BytesIO buffer dengan Excel file
        """
        # Prepare data
        export_data = []
        
        for i, session in enumerate(session_data):
            export_data.append({
                'Session': i + 1,
                'Timestamp': session['timestamp'].strftime('%Y-%m-%d %H:%M:%S'),
                'User Input (Snippet)': session['user_input'][:50] + '...' if len(session['user_input']) > 50 else session['user_input'],
                'Humane Score (%)': round(session['response']['humane_score'], 2),
                'Risk Score': round(session['risk_score'], 3),
                'Bias Detected': 'Yes' if session['bias_audit']['bias_detected'] else 'No',
                'Bias Score': round(session['bias_audit']['bias_score'], 3),
                'Quantum State': round(session['quantum_state'], 2)
            })
        
        df = pd.DataFrame(export_data)
        
        # Write to Excel buffer
        buffer = io.BytesIO()
        
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Sessions', index=False)
            
            # Add summary sheet
            summary_data = {
                'Metric': [
                    'Total Sessions',
                    'Avg Humane Score (%)',
                    'Avg Risk Score',
                    'Bias Detection Rate (%)',
                    'Sessions with High Risk'
                ],
                'Value': [
                    len(session_data),
                    round(df['Humane Score (%)'].mean(), 2),
                    round(df['Risk Score'].mean(), 3),
                    round((df['Bias Detected'] == 'Yes').sum() / len(df) * 100, 2),
                    (df['Risk Score'] >= 0.7).sum()
                ]
            }
            
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)
        
        buffer.seek(0)
        return buffer
    
    def export_sessions_to_csv(self, session_data: List[Dict]) -> io.BytesIO:
        """
        Export session data ke CSV
        
        Returns:
            BytesIO buffer dengan CSV file
        """
        # Prepare data (sama seperti Excel)
        export_data = []
        
        for i, session in enumerate(session_data):
            export_data.append({
                'Session': i + 1,
                'Timestamp': session['timestamp'].strftime('%Y-%m-%d %H:%M:%S'),
                'User_Input_Snippet': session['user_input'][:100].replace('\n', ' '),
                'Humane_Score_Pct': round(session['response']['humane_score'], 2),
                'Risk_Score': round(session['risk_score'], 3),
                'Bias_Detected': 'Yes' if session['bias_audit']['bias_detected'] else 'No',
                'Bias_Score': round(session['bias_audit']['bias_score'], 3),
                'Quantum_State': round(session['quantum_state'], 2)
            })
        
        df = pd.DataFrame(export_data)
        
        # Write to CSV buffer
        buffer = io.BytesIO()
        df.to_csv(buffer, index=False, encoding='utf-8')
        buffer.seek(0)
        
        return buffer
    
    def generate_template_pdf(self, template_type: str, user_name: str,
                             goals: List[str], session_data: List[Dict]) -> io.BytesIO:
        """
        Generate template PDF
        
        Returns:
            BytesIO buffer dengan PDF file
        """
        pdf = FPDF()
        pdf.add_page()
        
        # Header
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, f'{template_type}', ln=True, align='C')
        
        pdf.set_font('Arial', '', 10)
        pdf.cell(0, 8, f'For: {user_name}', ln=True, align='C')
        pdf.cell(0, 8, f'Generated: {datetime.date.today().strftime("%d/%m/%Y")}', ln=True, align='C')
        pdf.ln(5)
        
        # Goals
        if goals:
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Your Goals:', ln=True)
            pdf.set_font('Arial', '', 10)
            for goal in goals:
                pdf.cell(0, 6, f'  - {goal}', ln=True)
            pdf.ln(5)
        
        # Template content
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Template Instructions:', ln=True)
        pdf.set_font('Arial', '', 10)
        
        if template_type == "CBT Thought Record":
            pdf.multi_cell(w=pdf.epw, h=6, txt=
                "1. Situation: Describe the situation that triggered negative thoughts\n"
                "2. Automatic Thought: What went through your mind?\n"
                "3. Evidence For: What supports this thought?\n"
                "4. Evidence Against: What contradicts this thought?\n"
                "5. Alternative Thought: What's a more balanced perspective?\n"
                "6. Outcome: How do you feel now after reframing?\n\n"
                "Use this template daily to challenge cognitive distortions."
            )
        
        elif template_type == "Daily Mood Journal":
            pdf.multi_cell(w=pdf.epw, h=6, txt=
                "Track your mood daily:\n\n"
                "Date: _____________\n"
                "Morning Mood (1-10): ____\n"
                "Afternoon Mood (1-10): ____\n"
                "Evening Mood (1-10): ____\n\n"
                "Activities Today:\n"
                "- ____________________\n"
                "- ____________________\n\n"
                "Positive Moments:\n"
                "- ____________________\n\n"
                "Challenges:\n"
                "- ____________________\n\n"
                "Coping Strategies Used:\n"
                "- ____________________\n"
            )
        
        elif template_type == "Anxiety Tracking Log":
            pdf.multi_cell(w=pdf.epw, h=6, txt=
                "Track anxiety episodes:\n\n"
                "Date/Time: _____________\n"
                "Trigger: __________________\n"
                "Anxiety Level (0-10): ____\n"
                "Physical Symptoms: __________________\n"
                "Coping Strategy: __________________\n"
                "Effectiveness (1-10): ____\n\n"
                "Common Coping Strategies:\n"
                "- Deep breathing (4-4-6)\n"
                "- Progressive muscle relaxation\n"
                "- Grounding (5-4-3-2-1)\n"
                "- Positive self-talk\n"
            )
        
        else:
            pdf.multi_cell(w=pdf.epw, h=6, txt=
                f"Template for {template_type} is being developed.\n"
                "For now, use this space to write your own notes and reflections."
            )
        
        # Session stats if available
        if session_data:
            pdf.ln(10)
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Your Progress Stats:', ln=True)
            pdf.set_font('Arial', '', 10)
            
            avg_humane = np.mean([s['response']['humane_score'] for s in session_data])
            avg_risk = np.mean([s['risk_score'] for s in session_data])
            
            pdf.cell(0, 6, f'Total Sessions Completed: {len(session_data)}', ln=True)
            pdf.cell(0, 6, f'Average Humane Score: {avg_humane:.1f}%', ln=True)
            pdf.cell(0, 6, f'Average Risk Score: {avg_risk:.2f}', ln=True)
        
        # Footer
        pdf.ln(10)
        pdf.set_font('Arial', 'I', 8)
        pdf.multi_cell(w=pdf.epw, h=5, txt=
            'Disclaimer: This template is for self-help and educational purposes only. '
            'It is NOT a substitute for professional mental health treatment. '
            'If you are experiencing severe distress, please consult a mental health professional.'
        )
        
        # Output to buffer
        buffer = io.BytesIO()
        pdf_output = pdf.output()
        buffer.write(pdf_output)
        buffer.seek(0)
        
        return buffer
    
    def generate_progress_report_pdf(self, user_name: str, tracker, 
                                     session_data: List[Dict]) -> io.BytesIO:
        """
        Generate comprehensive progress report PDF
        
        Returns:
            BytesIO buffer dengan PDF file
        """
        pdf = FPDF()
        pdf.add_page()
        
        # Title
        pdf.set_font('Arial', 'B', 18)
        pdf.cell(0, 12, 'Mental Health Progress Report', ln=True, align='C')
        
        pdf.set_font('Arial', '', 10)
        pdf.cell(0, 8, f'User: {user_name}', ln=True, align='C')
        pdf.cell(0, 8, f'Report Generated: {datetime.date.today().strftime("%d %B %Y")}', ln=True, align='C')
        pdf.ln(8)
        
        # Progress Summary
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, 'Progress Summary', ln=True)
        pdf.ln(3)
        
        metrics = tracker.calculate_progress()
        
        pdf.set_font('Arial', '', 11)
        pdf.cell(0, 7, f'Total Sessions Completed: {metrics["total_sessions"]}', ln=True)
        pdf.cell(0, 7, f'Anxiety Reduction: {metrics["anxiety_reduction"]:.1f}%', ln=True)
        pdf.cell(0, 7, f'Average Humane Score: {metrics["avg_humane_score"]:.1f}%', ln=True)
        
        learning_type = 'Double-Loop (+15% boost)' if metrics['double_loop_detected'] else 'Single-Loop'
        pdf.cell(0, 7, f'Learning Type: {learning_type}', ln=True)
        pdf.ln(5)
        
        # Interpretation
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Interpretation:', ln=True)
        pdf.set_font('Arial', '', 10)
        
        if metrics['anxiety_reduction'] > 25:
            interpretation = 'Excellent progress! You are exceeding the benchmark (25% reduction).'
        elif metrics['anxiety_reduction'] > 10:
            interpretation = 'Good progress! You are on the right track.'
        else:
            interpretation = 'Keep going! Progress takes time and consistency.'
        
        pdf.multi_cell(w=pdf.epw, h=6, txt=interpretation)
        pdf.ln(5)
        
        # Risk Analysis
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Risk Analysis:', ln=True)
        pdf.set_font('Arial', '', 10)
        
        avg_risk = np.mean([s['risk_score'] for s in session_data])
        high_risk_count = sum(1 for s in session_data if s['risk_score'] >= 0.7)
        
        pdf.cell(0, 6, f'Average Risk Score: {avg_risk:.2f}', ln=True)
        pdf.cell(0, 6, f'High Risk Sessions: {high_risk_count} out of {len(session_data)}', ln=True)
        pdf.ln(5)
        
        # Bias & Ethics
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Ethics & Bias Audit:', ln=True)
        pdf.set_font('Arial', '', 10)
        
        bias_count = sum(1 for s in session_data if s['bias_audit']['bias_detected'])
        bias_rate = (bias_count / len(session_data) * 100) if session_data else 0
        
        pdf.cell(0, 6, f'Bias Detection Rate: {bias_rate:.1f}%', ln=True)
        pdf.cell(0, 6, f'Ethics Status: {"PASS" if bias_rate < 10 else "REVIEW NEEDED"}', ln=True)
        pdf.ln(5)
        
        # Recommendations
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Recommendations:', ln=True)
        pdf.set_font('Arial', '', 10)
        
        recommendations = [
            'Continue your CBT sessions with consistency',
            'Track daily mood to identify patterns',
            'Practice recommended coping techniques daily',
            'Consider increasing session frequency if anxiety remains high'
        ]
        
        if metrics['double_loop_detected']:
            recommendations.append('You are showing deep reflection - maintain this mindset!')
        
        if avg_risk >= 0.5:
            recommendations.append('Consider professional consultation alongside CBT')
        
        for i, rec in enumerate(recommendations, 1):
            pdf.multi_cell(w=pdf.epw, h=6, txt=f'{i}. {rec}')
        
        pdf.ln(8)
        
        # Disclaimer
        pdf.set_font('Arial', 'I', 8)
        pdf.multi_cell(w=pdf.epw, h=5, txt=
            'DISCLAIMER: This report is generated by an AI-powered mental health companion tool. '
            'It provides estimates and guidance based on your interactions, but is NOT a substitute '
            'for professional mental health diagnosis or treatment. For serious mental health concerns, '
            'please consult a qualified psychologist, psychiatrist, or counselor.'
        )
        
        # Footer
        pdf.ln(5)
        pdf.set_font('Arial', '', 8)
        pdf.cell(0, 5, f'Created by Ary HH (aryhharyanto@proton.me)', ln=True, align='C')
        pdf.cell(0, 5, 'Humane AI Mental Health Companion Optimizer', ln=True, align='C')
        
        # Output to buffer
        buffer = io.BytesIO()
        pdf_output = pdf.output()
        buffer.write(pdf_output)
        buffer.seek(0)
        
        return buffer
