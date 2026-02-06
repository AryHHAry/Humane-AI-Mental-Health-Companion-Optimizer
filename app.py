"""
Humane AI Mental Health Companion Optimizer
Web App untuk Mental Health Support berbasis CBT dengan Quantum-Inspired Personalization

Author: Ary HH (aryhharyanto@proton.me)
Non-Open-Source Project
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime
from typing import Dict, List, Tuple, Optional
import json
import io

# Import modules
from utils.cbt_engine import CBTEngine
from utils.bias_auditor import BiasAuditor
from utils.personalization import PersonalizationEngine
from utils.progress_tracker import ProgressTracker
from utils.quantum_sim import QuantumSimulator
from utils.risk_assessor import RiskAssessor
from utils.optimizer import SessionOptimizer
from utils.export_handler import ExportHandler

# Page config
st.set_page_config(
    page_title="Humane AI Mental Health Companion",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 2px solid #ffc107;
        border-radius: 5px;
        padding: 1rem;
        margin: 1rem 0;
    }
    .metric-card {
        background-color: #f8f9fa;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #6c757d;
        border-top: 1px solid #dee2e6;
        margin-top: 3rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'session_data' not in st.session_state:
    st.session_state.session_data = []
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {}

def main():
    # Header
    st.markdown('<h1 class="main-header">🧠 Humane AI Mental Health Companion Optimizer</h1>', unsafe_allow_html=True)
    
    # Vision Section
    with st.expander("📋 Tentang Tool Ini", expanded=False):
        st.markdown("""
        ### Vision
        Tool ini bertujuan membangun **micro SaaS Humane AI Mental Health Companion** untuk Indonesia, 
        membantu user optimasi support mental via **CBT humane** dan **quantum-inspired personalization**, 
        mencegah overload dengan collective responsibility untuk tren 2026 dan scale ke **corporate wellness B2B**.
        
        **Fitur Utama:**
        - 💬 Chatbot Interaktif dengan CBT Sessions
        - 🔍 Bias/Ethics Audit Built-in
        - 🎯 Personalization Engine berbasis Feedback
        - 📊 Progress Tracker dengan Single/Double-Loop Learning
        - 📚 Guidance Bundling (Ebook Templates)
        - 🔒 Privacy Mode (End-to-End Encryption)
        - 🎤 Voice Integration (Speech-to-Text)
        - 👥 Community Anonymous Sharing
        - ⚠️ Alert Escalation untuk High Risk
        - 📈 Analytics Dashboard
        
        **Market Opportunity:** 
        WHO melaporkan 1 dari 4 orang butuh mental health support. Market edtech/healthtech $7B 
        dengan subscription $10-$29/bulan. Potensi scale ke B2B corporate wellness dengan HIPAA compliance.
        """)
    
    # Warning Box
    st.markdown("""
    <div class="warning-box" role="alert" aria-label="Disclaimer">
        <strong>⚠️ Disclaimer Penting:</strong><br>
        Tool ini memberikan estimasi kasar dan <strong>BUKAN pengganti terapi profesional</strong>. 
        Untuk kondisi mental health serius, konsultasi dengan ahli/psikolog/psikiater sangat direkomendasikan.
    </div>
    """, unsafe_allow_html=True)
    
    # Language Selection
    lang = st.sidebar.selectbox(
        "🌐 Language / Bahasa",
        ["Indonesia", "English"],
        index=0
    )
    
    # Sidebar - User Parameters
    st.sidebar.header("⚙️ Pengaturan Pengguna" if lang == "Indonesia" else "⚙️ User Settings")
    
    user_name = st.sidebar.text_input(
        "Nama" if lang == "Indonesia" else "Name",
        value="Anonymous",
        help="Nama Anda (opsional, default Anonymous)"
    )
    
    session_date = st.sidebar.date_input(
        "Tanggal" if lang == "Indonesia" else "Date",
        value=datetime.date.today()
    )
    
    user_goals = st.sidebar.multiselect(
        "Tujuan" if lang == "Indonesia" else "Goals",
        ["Anxiety Reduction", "Habit Building", "Stress Management", "Mood Improvement", "Sleep Quality"],
        default=["Anxiety Reduction"],
        help="Pilih tujuan mental health Anda"
    )
    
    sensitivity_level = st.sidebar.select_slider(
        "Sensitivity Level",
        options=["Mild", "Moderate", "Severe"],
        value="Moderate",
        help="Tingkat sensitivitas untuk trigger warnings"
    )
    
    # Ethics Constraints
    st.sidebar.subheader("🛡️ Ethics & Bias Settings")
    
    bias_threshold = st.sidebar.slider(
        "Bias Threshold",
        min_value=0.0,
        max_value=0.1,
        value=0.05,
        step=0.01,
        help="Threshold maksimal untuk bias detection (lower = stricter)"
    )
    
    humane_score_min = st.sidebar.slider(
        "Minimum Humane Score (%)",
        min_value=50,
        max_value=100,
        value=80,
        step=5,
        help="Skor humane minimal yang diterima"
    )
    
    # Quantum Parameters
    st.sidebar.subheader("⚛️ Quantum Personalization")
    
    quantum_entanglement = st.sidebar.slider(
        "Entanglement Rate (Emotional Uncertainty)",
        min_value=0.0,
        max_value=1.0,
        value=0.5,
        step=0.1,
        help="Tingkat uncertainty untuk personalisasi emosi (0=stabil, 1=high variance)"
    )
    
    # Session Settings
    session_length = st.sidebar.selectbox(
        "Durasi Sesi" if lang == "Indonesia" else "Session Length",
        ["Short (15 min)", "Medium (30 min)", "Long (60 min)"],
        index=1
    )
    
    feedback_frequency = st.sidebar.selectbox(
        "Frekuensi Check-in" if lang == "Indonesia" else "Check-in Frequency",
        ["Daily", "Weekly", "Bi-weekly", "Monthly"],
        index=0
    )
    
    data_retention = st.sidebar.selectbox(
        "Data Retention Policy",
        ["Anonymous (Immediate Delete)", "7 Days", "30 Days", "1 Year"],
        index=1
    )
    
    escalation_threshold = st.sidebar.slider(
        "Escalation Threshold (Risk Alert)",
        min_value=0.5,
        max_value=1.0,
        value=0.7,
        step=0.05,
        help="Threshold untuk alert ke professional help"
    )
    
    # Main Tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "💬 Chatbot CBT",
        "📊 Progress Tracker",
        "🔍 Ethics Audit",
        "📚 Guidance & Templates",
        "🎯 What-If Scenarios",
        "📈 Analytics Dashboard"
    ])
    
    # Tab 1: Chatbot CBT
    with tab1:
        st.header("💬 Chatbot Interaktif dengan CBT Sessions")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            # Chat Input
            st.subheader("Input Anda")
            
            input_method = st.radio(
                "Metode Input" if lang == "Indonesia" else "Input Method",
                ["Text", "Voice (Speech-to-Text)"],
                horizontal=True
            )
            
            user_input = ""
            
            if input_method == "Text":
                user_input = st.text_area(
                    "Ceritakan yang Anda rasakan:" if lang == "Indonesia" else "Tell us how you feel:",
                    placeholder="Contoh: Saya merasa stres dengan pekerjaan, cemas dengan deadline...",
                    height=150
                )
            else:
                st.info("🎤 Fitur Voice Input akan tersedia segera. Untuk saat ini, gunakan Text Input.")
                # Placeholder untuk future voice integration
                if st.button("🎤 Mulai Recording"):
                    st.warning("Voice input sedang dalam development. Gunakan text input sementara.")
            
            if st.button("📤 Submit", type="primary", disabled=not user_input):
                if user_input:
                    # Process with CBT Engine
                    with st.spinner("Memproses dengan CBT Engine..."):
                        cbt_engine = CBTEngine(
                            goals=user_goals,
                            sensitivity=sensitivity_level,
                            bias_threshold=bias_threshold,
                            humane_min=humane_score_min,
                            language=lang
                        )
                        
                        response = cbt_engine.generate_response(user_input)
                        
                        # Bias Audit
                        auditor = BiasAuditor(threshold=bias_threshold)
                        bias_result = auditor.audit_response(response['text'], user_input)
                        
                        # Risk Assessment
                        risk_assessor = RiskAssessor(escalation_threshold)
                        risk_score = risk_assessor.assess_risk(user_input, response)
                        
                        # Store in session
                        session_entry = {
                            'timestamp': datetime.datetime.now(),
                            'user_input': user_input,
                            'response': response,
                            'bias_audit': bias_result,
                            'risk_score': risk_score,
                            'quantum_state': quantum_entanglement
                        }
                        
                        st.session_state.chat_history.append(session_entry)
                        st.session_state.session_data.append(session_entry)
                        
                        st.success("✅ Response generated!")
                        st.rerun()
        
        with col2:
            st.subheader("📊 Real-time Metrics")
            
            if st.session_state.chat_history:
                latest = st.session_state.chat_history[-1]
                
                # Humane Score
                st.metric(
                    "Humane Score",
                    f"{latest['response']['humane_score']:.1f}%",
                    delta=f"Min: {humane_score_min}%"
                )
                
                # Risk Score
                risk_color = "🟢" if latest['risk_score'] < 0.5 else "🟡" if latest['risk_score'] < 0.7 else "🔴"
                st.metric(
                    "Risk Score",
                    f"{risk_color} {latest['risk_score']:.2f}",
                    delta="High" if latest['risk_score'] >= escalation_threshold else "Normal"
                )
                
                # Bias Status
                bias_status = "✅ Clean" if latest['bias_audit']['bias_detected'] == False else "⚠️ Detected"
                st.metric(
                    "Bias Status",
                    bias_status,
                    delta=f"Threshold: {bias_threshold}"
                )
                
                # Quantum Uncertainty
                st.metric(
                    "Emotional Uncertainty",
                    f"{latest['quantum_state']:.2f}",
                    delta="Stable" if latest['quantum_state'] < 0.3 else "Variable"
                )
        
        # Display Chat History
        st.subheader("📜 Riwayat Chat")
        
        if st.session_state.chat_history:
            for i, entry in enumerate(reversed(st.session_state.chat_history)):
                with st.expander(f"Sesi {len(st.session_state.chat_history) - i} - {entry['timestamp'].strftime('%d/%m/%Y %H:%M')}"):
                    st.markdown(f"**Anda:** {entry['user_input']}")
                    st.markdown(f"**AI Companion:** {entry['response']['text']}")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.caption(f"Humane Score: {entry['response']['humane_score']:.1f}%")
                    with col2:
                        st.caption(f"Risk: {entry['risk_score']:.2f}")
                    with col3:
                        bias_txt = "No Bias" if not entry['bias_audit']['bias_detected'] else "Bias Detected"
                        st.caption(f"Bias: {bias_txt}")
                    
                    # Escalation Alert
                    if entry['risk_score'] >= escalation_threshold:
                        st.error(f"⚠️ **ALERT:** Risk score tinggi ({entry['risk_score']:.2f}). Kami sangat menyarankan untuk menghubungi profesional mental health.")
                        st.markdown("**Hotline Crisis:**")
                        st.markdown("- 119 ext 8 (Indonesia Crisis Hotline)")
                        st.markdown("- WhatsApp: +62 811-1122-0011")
        else:
            st.info("Belum ada riwayat chat. Mulai dengan mengetik perasaan Anda di atas.")
    
    # Tab 2: Progress Tracker
    with tab2:
        st.header("📊 Progress Tracker & Learning Evolution")
        
        if st.session_state.session_data:
            tracker = ProgressTracker(st.session_state.session_data)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📈 Anxiety Level Over Time")
                fig = tracker.plot_anxiety_progress()
                st.pyplot(fig)
            
            with col2:
                st.subheader("🎯 Humane Score Trend")
                fig = tracker.plot_humane_trend()
                st.pyplot(fig)
            
            # Progress Metrics
            st.subheader("📊 Progress Summary")
            
            progress_metrics = tracker.calculate_progress()
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    "Total Sessions",
                    progress_metrics['total_sessions']
                )
            
            with col2:
                anxiety_change = progress_metrics['anxiety_reduction']
                st.metric(
                    "Anxiety Reduction",
                    f"{anxiety_change:.1f}%",
                    delta=f"{anxiety_change:.1f}%" if anxiety_change > 0 else "No change"
                )
            
            with col3:
                st.metric(
                    "Avg Humane Score",
                    f"{progress_metrics['avg_humane_score']:.1f}%"
                )
            
            with col4:
                learning_type = "Double-Loop" if progress_metrics['double_loop_detected'] else "Single-Loop"
                st.metric(
                    "Learning Type",
                    learning_type,
                    delta="+15% boost" if progress_metrics['double_loop_detected'] else "Normal"
                )
            
            # Quantum Entanglement Network
            st.subheader("⚛️ Emotional Uncertainty Network (Quantum-Inspired)")
            quantum_sim = QuantumSimulator(quantum_entanglement)
            fig = quantum_sim.visualize_entanglement_network(len(st.session_state.session_data))
            st.pyplot(fig)
            
            st.caption("Network menunjukkan entanglement emosi antar sesi. Node lebih besar = uncertainty lebih tinggi.")
            
        else:
            st.info("Belum ada data sesi. Mulai chatbot untuk tracking progress.")
    
    # Tab 3: Ethics Audit
    with tab3:
        st.header("🔍 Bias & Ethics Audit Dashboard")
        
        if st.session_state.session_data:
            auditor = BiasAuditor(threshold=bias_threshold)
            
            # Overall Audit
            st.subheader("📋 Overall Ethics Summary")
            
            total_sessions = len(st.session_state.session_data)
            bias_detected_count = sum(1 for s in st.session_state.session_data if s['bias_audit']['bias_detected'])
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Total Audited Sessions",
                    total_sessions
                )
            
            with col2:
                bias_rate = (bias_detected_count / total_sessions * 100) if total_sessions > 0 else 0
                st.metric(
                    "Bias Detection Rate",
                    f"{bias_rate:.1f}%",
                    delta="Good" if bias_rate < 5 else "Review Needed"
                )
            
            with col3:
                avg_humane = np.mean([s['response']['humane_score'] for s in st.session_state.session_data])
                st.metric(
                    "Avg Humane Score",
                    f"{avg_humane:.1f}%",
                    delta="Pass" if avg_humane >= humane_score_min else "Below Threshold"
                )
            
            # Detailed Audit Table
            st.subheader("📊 Detailed Audit Log")
            
            audit_data = []
            for i, session in enumerate(st.session_state.session_data):
                audit_data.append({
                    'Session': i + 1,
                    'Timestamp': session['timestamp'].strftime('%d/%m/%Y %H:%M'),
                    'Bias Detected': '❌' if session['bias_audit']['bias_detected'] else '✅',
                    'Bias Score': f"{session['bias_audit']['bias_score']:.3f}",
                    'Humane Score': f"{session['response']['humane_score']:.1f}%",
                    'Ethics Pass': '✅' if session['response']['humane_score'] >= humane_score_min else '⚠️'
                })
            
            df_audit = pd.DataFrame(audit_data)
            st.dataframe(df_audit, use_container_width=True)
            
            # Fairness Metrics
            st.subheader("⚖️ Fairness Metrics")
            
            fairness_metrics = auditor.calculate_fairness_metrics(st.session_state.session_data)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Bias Distribution:**")
                fig, ax = plt.subplots(figsize=(6, 4))
                labels = ['No Bias', 'Bias Detected']
                sizes = [total_sessions - bias_detected_count, bias_detected_count]
                colors = ['#2ecc71', '#e74c3c']
                ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
                ax.axis('equal')
                st.pyplot(fig)
            
            with col2:
                st.markdown("**Humane Score Distribution:**")
                humane_scores = [s['response']['humane_score'] for s in st.session_state.session_data]
                fig, ax = plt.subplots(figsize=(6, 4))
                ax.hist(humane_scores, bins=10, color='#3498db', edgecolor='black', alpha=0.7)
                ax.axvline(humane_score_min, color='r', linestyle='--', label=f'Min Threshold ({humane_score_min}%)')
                ax.set_xlabel('Humane Score (%)')
                ax.set_ylabel('Frequency')
                ax.legend()
                st.pyplot(fig)
        
        else:
            st.info("Belum ada data untuk audit. Mulai chatbot untuk ethics audit.")
    
    # Tab 4: Guidance & Templates
    with tab4:
        st.header("📚 Guidance Bundling & Ebook Templates")
        
        st.markdown("""
        ### Template Journaling & CBT Exercises
        
        Berikut adalah template yang dapat Anda download untuk mendukung terapi mental health Anda:
        """)
        
        # Template Options
        template_type = st.selectbox(
            "Pilih Template",
            [
                "CBT Thought Record",
                "Daily Mood Journal",
                "Anxiety Tracking Log",
                "Gratitude Journal",
                "Sleep Hygiene Checklist",
                "Mindfulness Exercise Guide"
            ]
        )
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader(f"📄 Preview: {template_type}")
            
            # Preview content based on template type
            if template_type == "CBT Thought Record":
                st.markdown("""
                **Thought Record Template**
                
                | Situation | Automatic Thought | Evidence For | Evidence Against | Alternative Thought | Outcome |
                |-----------|-------------------|--------------|------------------|---------------------|---------|
                | (Describe) | (What went through your mind?) | (What supports this?) | (What contradicts this?) | (More balanced thought?) | (How do you feel now?) |
                
                **Instruksi:**
                1. Identifikasi situasi yang memicu pikiran negatif
                2. Tuliskan pikiran otomatis yang muncul
                3. Kumpulkan bukti yang mendukung dan menentang pikiran tersebut
                4. Buat pikiran alternatif yang lebih seimbang
                5. Evaluasi perubahan emosi setelah reframing
                """)
            
            elif template_type == "Daily Mood Journal":
                st.markdown("""
                **Daily Mood Journal Template**
                
                **Tanggal:** ___________
                
                **Mood Rating (1-10):**
                - Morning: ___
                - Afternoon: ___
                - Evening: ___
                
                **Activities Today:**
                - ___________________
                - ___________________
                
                **Positive Moments:**
                - ___________________
                - ___________________
                
                **Challenges:**
                - ___________________
                - ___________________
                
                **Coping Strategies Used:**
                - ___________________
                
                **Notes:**
                ___________________________________
                """)
            
            elif template_type == "Anxiety Tracking Log":
                st.markdown("""
                **Anxiety Tracking Log**
                
                | Date | Trigger | Anxiety Level (0-10) | Physical Symptoms | Coping Strategy | Effectiveness (1-10) |
                |------|---------|---------------------|-------------------|-----------------|---------------------|
                |      |         |                     |                   |                 |                     |
                
                **Common Physical Symptoms:**
                - Racing heart
                - Sweating
                - Trembling
                - Shortness of breath
                - Nausea
                - Dizziness
                
                **Coping Strategies:**
                - Deep breathing
                - Progressive muscle relaxation
                - Grounding techniques
                - Positive self-talk
                - Distraction
                """)
            
            else:
                st.markdown(f"""
                **{template_type}**
                
                Template ini sedang dalam development. 
                Untuk saat ini, gunakan template yang tersedia.
                """)
        
        with col2:
            st.subheader("📥 Download")
            
            # Generate personalized template
            if st.session_state.session_data:
                st.markdown("**Personalized untuk:**")
                st.markdown(f"- Nama: {user_name}")
                st.markdown(f"- Goals: {', '.join(user_goals)}")
                st.markdown(f"- Total Sessions: {len(st.session_state.session_data)}")
            
            # Export options
            export_handler = ExportHandler()
            
            if st.button("📄 Download PDF", use_container_width=True):
                with st.spinner("Generating PDF..."):
                    pdf_buffer = export_handler.generate_template_pdf(
                        template_type,
                        user_name,
                        user_goals,
                        st.session_state.session_data if st.session_state.session_data else []
                    )
                    
                    st.download_button(
                        label="💾 Download Template PDF",
                        data=pdf_buffer,
                        file_name=f"{template_type.replace(' ', '_')}_template.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
            
            if st.session_state.session_data:
                if st.button("📊 Download Progress Report (PDF)", use_container_width=True):
                    with st.spinner("Generating Progress Report..."):
                        tracker = ProgressTracker(st.session_state.session_data)
                        report_buffer = export_handler.generate_progress_report_pdf(
                            user_name,
                            tracker,
                            st.session_state.session_data
                        )
                        
                        st.download_button(
                            label="💾 Download Report PDF",
                            data=report_buffer,
                            file_name=f"Progress_Report_{user_name}_{datetime.date.today()}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
    
    # Tab 5: What-If Scenarios
    with tab5:
        st.header("🎯 What-If Scenario Simulation")
        
        st.markdown("""
        Simulasikan berbagai skenario dengan mengubah parameter untuk melihat dampaknya terhadap 
        **Humane Score**, **Risk Level**, dan **Anxiety Reduction**.
        """)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("⚙️ Scenario Parameters")
            
            scenario_goals = st.multiselect(
                "Goals (What-If)",
                ["Anxiety Reduction", "Habit Building", "Stress Management", "Mood Improvement", "Sleep Quality"],
                default=["Anxiety Reduction", "Stress Management"]
            )
            
            scenario_sensitivity = st.select_slider(
                "Sensitivity Level (What-If)",
                options=["Mild", "Moderate", "Severe"],
                value="Moderate"
            )
            
            scenario_quantum = st.slider(
                "Quantum Entanglement (What-If)",
                min_value=0.0,
                max_value=1.0,
                value=0.3,
                step=0.1
            )
            
            scenario_sessions = st.slider(
                "Number of Sessions (Projection)",
                min_value=1,
                max_value=20,
                value=5
            )
            
            if st.button("🚀 Run Simulation", type="primary"):
                with st.spinner("Running scenario simulation..."):
                    # Simulate scenario
                    optimizer = SessionOptimizer(
                        goals=scenario_goals,
                        sensitivity=scenario_sensitivity,
                        quantum_state=scenario_quantum,
                        humane_min=humane_score_min,
                        risk_threshold=escalation_threshold
                    )
                    
                    simulation_results = optimizer.simulate_multi_session(scenario_sessions)
                    
                    st.session_state.simulation_results = simulation_results
                    st.success("✅ Simulation complete!")
        
        with col2:
            st.subheader("📊 Simulation Results")
            
            if 'simulation_results' in st.session_state:
                results = st.session_state.simulation_results
                
                # Key Metrics
                col_a, col_b = st.columns(2)
                
                with col_a:
                    st.metric(
                        "Projected Anxiety Reduction",
                        f"{results['anxiety_reduction']:.1f}%",
                        delta=f"±{results['confidence_interval']:.1f}%"
                    )
                    
                    st.metric(
                        "Avg Humane Score",
                        f"{results['avg_humane_score']:.1f}%",
                        delta="Pass" if results['avg_humane_score'] >= humane_score_min else "Below"
                    )
                
                with col_b:
                    st.metric(
                        "Avg Risk Score",
                        f"{results['avg_risk']:.2f}",
                        delta="Safe" if results['avg_risk'] < escalation_threshold else "Alert"
                    )
                    
                    st.metric(
                        "Time Investment",
                        f"{results['total_time_hours']:.1f} hours"
                    )
                
                # Recommendations
                st.markdown("### 💡 Actionable Recommendations")
                for i, rec in enumerate(results['recommendations'], 1):
                    st.markdown(f"{i}. {rec}")
                
                # Session Projection Chart
                st.markdown("### 📈 Multi-Session Projection")
                
                fig, ax = plt.subplots(figsize=(10, 5))
                
                sessions = list(range(1, len(results['session_projections']) + 1))
                anxiety_levels = [s['anxiety_level'] for s in results['session_projections']]
                humane_scores = [s['humane_score'] for s in results['session_projections']]
                
                ax.plot(sessions, anxiety_levels, marker='o', label='Anxiety Level', color='#e74c3c', linewidth=2)
                ax.plot(sessions, humane_scores, marker='s', label='Humane Score', color='#2ecc71', linewidth=2)
                
                ax.set_xlabel('Session Number')
                ax.set_ylabel('Score')
                ax.set_title('Projected Progress Over Sessions')
                ax.legend()
                ax.grid(True, alpha=0.3)
                
                st.pyplot(fig)
            
            else:
                st.info("Run simulation untuk melihat hasil proyeksi.")
        
        # Comparison with Benchmark
        st.subheader("📊 Comparison vs Benchmark (APA 2026)")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**Your Projected Results:**")
            if 'simulation_results' in st.session_state:
                st.markdown(f"- Anxiety Reduction: {st.session_state.simulation_results['anxiety_reduction']:.1f}%")
            else:
                st.markdown("- Run simulation first")
        
        with col2:
            st.markdown("**Industry Benchmark:**")
            st.markdown("- Anxiety Reduction: 25%")
            st.markdown("- Humane Score: 85%")
            st.markdown("- Risk Rate: <0.3")
        
        with col3:
            st.markdown("**Performance:**")
            if 'simulation_results' in st.session_state:
                results = st.session_state.simulation_results
                perf = (results['anxiety_reduction'] / 25) * 100
                status = "✅ Above" if perf >= 100 else "🟡 Below"
                st.markdown(f"- {status} Benchmark")
                st.markdown(f"- {perf:.0f}% of target")
            else:
                st.markdown("- Pending simulation")
    
    # Tab 6: Analytics Dashboard
    with tab6:
        st.header("📈 Analytics Dashboard")
        
        if st.session_state.session_data:
            st.subheader("🔍 User Insights (Privacy-Preserved)")
            
            # Anonymized metrics
            total_users = 1  # Current user (anonymized)
            total_sessions_global = len(st.session_state.session_data)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Active Users", total_users)
            
            with col2:
                st.metric("Total Sessions", total_sessions_global)
            
            with col3:
                avg_risk_global = np.mean([s['risk_score'] for s in st.session_state.session_data])
                st.metric("Avg Risk Score", f"{avg_risk_global:.2f}")
            
            with col4:
                high_risk_count = sum(1 for s in st.session_state.session_data if s['risk_score'] >= escalation_threshold)
                st.metric("High Risk Alerts", high_risk_count)
            
            # Trend Analysis
            st.subheader("📊 Trend Analysis")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Risk over time
                st.markdown("**Risk Score Trend:**")
                risk_scores = [s['risk_score'] for s in st.session_state.session_data]
                
                fig, ax = plt.subplots(figsize=(8, 4))
                ax.plot(range(1, len(risk_scores) + 1), risk_scores, marker='o', color='#e74c3c', linewidth=2)
                ax.axhline(y=escalation_threshold, color='orange', linestyle='--', label='Escalation Threshold')
                ax.fill_between(range(1, len(risk_scores) + 1), 0, escalation_threshold, alpha=0.1, color='green')
                ax.fill_between(range(1, len(risk_scores) + 1), escalation_threshold, 1, alpha=0.1, color='red')
                ax.set_xlabel('Session')
                ax.set_ylabel('Risk Score')
                ax.set_title('Risk Assessment Over Sessions')
                ax.legend()
                ax.grid(True, alpha=0.3)
                st.pyplot(fig)
            
            with col2:
                # Goals distribution
                st.markdown("**Goals Distribution:**")
                
                goals_count = {}
                for goal in user_goals:
                    goals_count[goal] = goals_count.get(goal, 0) + len(st.session_state.session_data)
                
                fig, ax = plt.subplots(figsize=(8, 4))
                goals_list = list(goals_count.keys())
                counts = list(goals_count.values())
                ax.barh(goals_list, counts, color='#3498db')
                ax.set_xlabel('Session Count')
                ax.set_title('Distribution of User Goals')
                ax.grid(True, alpha=0.3, axis='x')
                st.pyplot(fig)
            
            # Export Analytics
            st.subheader("📥 Export Analytics Data")
            
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📊 Export to Excel"):
                    export_handler = ExportHandler()
                    excel_buffer = export_handler.export_sessions_to_excel(st.session_state.session_data)
                    
                    st.download_button(
                        label="💾 Download Excel File",
                        data=excel_buffer,
                        file_name=f"Analytics_Data_{user_name}_{datetime.date.today()}.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )
            
            with col2:
                if st.button("📄 Export to CSV"):
                    export_handler = ExportHandler()
                    csv_buffer = export_handler.export_sessions_to_csv(st.session_state.session_data)
                    
                    st.download_button(
                        label="💾 Download CSV File",
                        data=csv_buffer,
                        file_name=f"Analytics_Data_{user_name}_{datetime.date.today()}.csv",
                        mime="text/csv"
                    )
        
        else:
            st.info("Belum ada data untuk analytics. Mulai chatbot untuk menghasilkan insights.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class="footer">
        <p><strong>Created by Ary HH</strong> (<a href="mailto:aryhharyanto@proton.me">aryhharyanto@proton.me</a>)</p>
        <p>Untuk Humane AI Mental Health Companion Optimizer Indonesia</p>
        <p style="font-size: 0.9rem; color: #aaa;">
            Non-Open-Source Project | © 2026 | For Educational & Professional Mental Health Support
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
