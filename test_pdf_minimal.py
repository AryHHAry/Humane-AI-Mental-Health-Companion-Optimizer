import sys
import os
import datetime
from typing import List, Dict
import io

# Mocking parts of the system if needed, or just using enough data
sys.path.append(os.getcwd())

from utils.export_handler import ExportHandler

class MockTracker:
    def calculate_progress(self):
        return {
            "total_sessions": 5,
            "anxiety_reduction": 20.5,
            "avg_humane_score": 85.0,
            "double_loop_detected": True
        }

def test_pdf_generation():
    handler = ExportHandler()
    user_name = "Test User"
    goals = ["Anxiety Reduction", "Stress Management"]
    
    # Sample session data
    session_data = [
        {
            'timestamp': datetime.datetime.now(),
            'user_input': "I feel very anxious about work today.",
            'response': {'text': "It's normal to feel that way. Let's try some CBT.", 'humane_score': 88.0},
            'bias_audit': {'bias_detected': False, 'bias_score': 0.02},
            'risk_score': 0.3,
            'quantum_state': 0.5
        }
    ]
    
    print("Testing generate_template_pdf...")
    try:
        buffer = handler.generate_template_pdf("CBT Thought Record", user_name, goals, session_data)
        with open("test_template.pdf", "wb") as f:
            f.write(buffer.getbuffer())
        print("Success: generate_template_pdf")
    except Exception as e:
        print(f"Failed: generate_template_pdf - {e}")
        import traceback
        traceback.print_exc()

    print("\nTesting generate_progress_report_pdf...")
    try:
        tracker = MockTracker()
        buffer = handler.generate_progress_report_pdf(user_name, tracker, session_data)
        with open("test_report.pdf", "wb") as f:
            f.write(buffer.getbuffer())
        print("Success: generate_progress_report_pdf")
    except Exception as e:
        print(f"Failed: generate_progress_report_pdf - {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_pdf_generation()
