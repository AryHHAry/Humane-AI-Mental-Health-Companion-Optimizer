# 🧠 Humane AI Mental Health Companion Optimizer

**Micro SaaS Prototype untuk Mental Health Support berbasis CBT dengan Quantum-Inspired Personalization**

## 📋 Deskripsi

Humane AI Mental Health Companion Optimizer adalah web app prototype untuk mendukung kesehatan mental melalui:

- **CBT (Cognitive Behavioral Therapy)** - Chatbot interaktif dengan sesi terapi berbasis CBT
- **Bias/Ethics Audit** - Built-in auditor untuk memastikan respons AI humane dan bebas bias
- **Quantum-Inspired Personalization** - Simulasi uncertainty emosi untuk personalisasi tanpa bias
- **Progress Tracker** - Monitoring anxiety reduction dan learning evolution (single/double-loop)
- **Risk Assessment** - Deteksi high-risk situations dengan escalation alerts
- **Analytics Dashboard** - Insights user dengan privacy-preserved metrics
- **Export Capabilities** - Download templates, reports (PDF), dan data (Excel/CSV)

## 🎯 Vision

Tool ini bertujuan membangun **micro SaaS Humane AI Mental Health Companion** untuk Indonesia, membantu user optimasi support mental via CBT humane dan quantum-inspired personalization, mencegah overload dengan collective responsibility untuk tren 2026 dan scale ke **corporate wellness B2B**.

### Market Opportunity

- **WHO**: 1 dari 4 orang butuh mental health support
- **Market Size**: $7B edtech/healthtech dengan subscription $10-$29/bulan
- **Scale Potential**: B2B corporate wellness dengan HIPAA compliance dummy ($100k+ MRR)

## 🚀 Fitur Utama

### 1. 💬 Chatbot Interaktif dengan CBT Sessions
- Input text atau voice (speech-to-text placeholder)
- Response generation berbasis CBT frameworks
- Real-time metrics: Humane Score, Risk Score, Bias Status
- Escalation alerts untuk high-risk situations

### 2. 📊 Progress Tracker & Learning Evolution
- Track anxiety level over time
- Visualisasi humane score trend
- Deteksi single-loop vs double-loop learning
- Anxiety reduction benchmarking (vs APA 2026: 25%)

### 3. 🔍 Ethics & Bias Audit Dashboard
- Real-time bias detection
- Fairness metrics across sessions
- Compliance monitoring (humane score, bias threshold)
- Detailed audit logs

### 4. 📚 Guidance Bundling & Templates
- CBT Thought Record template
- Daily Mood Journal
- Anxiety Tracking Log
- Downloadable PDF templates
- Personalized progress reports

### 5. 🎯 What-If Scenario Simulation
- Interactive parameter tuning
- Multi-session projection
- Benchmark comparison (APA 2026)
- Optimization recommendations using PuLP

### 6. 📈 Analytics Dashboard
- Privacy-preserved user insights
- Trend analysis (risk, goals distribution)
- Export to Excel/CSV for further analysis

### 7. ⚛️ Quantum-Inspired Personalization
- Emotional uncertainty modeling
- Entanglement network visualization
- Adaptive personalization based on feedback

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python-based web framework)
- **Backend**: Python 3.9+
- **Data Analysis**: NumPy, Pandas, Matplotlib
- **Optimization**: PuLP (Linear Programming)
- **NLP**: vaderSentiment (sentiment analysis)
- **Export**: FPDF (PDF), openpyxl (Excel)
- **Visualization**: NetworkX (quantum network), Matplotlib

## 📦 Installation & Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Quick Start

1. **Clone atau Download Project**
   ```bash
   cd humane-ai-mental-health
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Application**
   ```bash
   streamlit run app.py
   ```

4. **Access Web App**
   - Buka browser dan navigasi ke `http://localhost:8501`
   - App akan otomatis reload saat ada perubahan code

## 📖 User Guide

### Getting Started

1. **Pengaturan Awal**
   - Pilih bahasa (Indonesia/English)
   - Set user name (default: Anonymous)
   - Pilih goals (Anxiety Reduction, Stress Management, dll.)
   - Atur sensitivity level dan ethics constraints

2. **Chatbot Session**
   - Ketik perasaan/situasi Anda di chatbot
   - Dapatkan CBT-based response dengan humane score
   - Monitor risk score dan bias audit real-time
   - Jika risk tinggi (>0.7), akan ada alert untuk escalation

3. **Track Progress**
   - Lihat grafik anxiety reduction over time
   - Monitor humane score trend
   - Identifikasi learning type (single/double-loop)

4. **Download Resources**
   - Download template journaling (PDF)
   - Export progress report (PDF)
   - Export analytics data (Excel/CSV)

5. **What-If Scenarios**
   - Simulasikan berbagai konfigurasi session
   - Lihat proyeksi hasil multi-session
   - Compare dengan benchmark industry

## 🔧 Configuration

### Ethics & Bias Settings
- **Bias Threshold**: 0.05 (default) - lower = stricter
- **Minimum Humane Score**: 80% (default)
- **Escalation Threshold**: 0.7 (default) - untuk high-risk alerts

### Quantum Personalization
- **Entanglement Rate**: 0-1 scale
  - 0-0.3: Low uncertainty (stable emotions)
  - 0.3-0.7: Medium uncertainty (balanced)
  - 0.7-1.0: High uncertainty (variable emotions)

### Session Settings
- **Duration**: Short (15min), Medium (30min), Long (60min)
- **Check-in Frequency**: Daily, Weekly, Bi-weekly, Monthly
- **Data Retention**: Anonymous, 7 days, 30 days, 1 year

## 📊 Formulas & Calculations

### Humane Score
```
Humane Score = (Bias Low × 30% + Well-Being Impact × 40% + Ethics × 30%) × 100%

Where:
- Bias Low = (1 - Bias Probability) × 100
- Well-Being Impact = Empathy markers score (0-100)
- Ethics = Actionability + No harm score (0-100)
```

### Risk Score
```
Risk Score = (Anxiety Level × 0.4 + Uncertainty × 0.3 + Feedback Miss × 0.3) × 1

Where:
- Anxiety Level = 0-1 (from sentiment + keywords)
- Uncertainty = Quantum entanglement rate (0-1)
- Feedback Miss = 0-1 (pattern dari feedback history)
```

### Anxiety Reduction
```
Reduction % = ((Anxiety Awal - Anxiety Akhir) / Anxiety Awal) × 100%

Double-Loop Bonus: +15% jika detected
```

## ⚠️ Important Disclaimers

1. **Bukan Pengganti Terapi Profesional**: Tool ini memberikan estimasi dan guidance, tetapi **BUKAN** pengganti terapi profesional. Untuk kondisi mental health serius, konsultasi dengan psikolog/psikiater sangat direkomendasikan.

2. **Crisis Hotlines**:
   - Indonesia: 119 ext 8
   - WhatsApp: +62 811-1122-0011
   - Email: konselingkeswa@gmail.com

3. **Data Privacy**: Tool ini saat ini menyimpan data di session state (tidak persistent). Untuk production, implement proper encryption dan HIPAA compliance.

## 🔐 Privacy & Security

- **Current**: Session-based storage (data hilang saat refresh)
- **Planned**: End-to-end encryption (dummy implementation)
- **Future**: HIPAA compliance untuk B2B enterprise

## 🎓 Educational Use

Tool ini cocok untuk:
- **Self-help**: Pengguna individu untuk mental health support
- **Education**: Mahasiswa psikologi untuk belajar CBT
- **Research**: Prototype untuk research mental health AI
- **Corporate**: Pilot program employee wellness

## 🚫 Non-Open-Source

**Important**: Project ini adalah **non-open-source** dan tidak untuk kolaborasi publik. Tidak ada lisensi open-source yang diterapkan. Untuk inquiry bisnis atau partnership, hubungi author.

## 👤 Author & Contact

**Created by**: Ary HH  
**Email**: aryhharyanto@proton.me  
**Purpose**: Humane AI Mental Health Companion Optimizer untuk Indonesia

## 🔮 Future Roadmap

### Phase 1 (Current - Prototype)
- ✅ CBT Chatbot with humane scoring
- ✅ Bias/Ethics audit
- ✅ Progress tracking
- ✅ What-if scenarios
- ✅ Export capabilities

### Phase 2 (MVP)
- [ ] Voice input integration (speech-to-text)
- [ ] Real quantum simulation (Pennylane/Qiskit)
- [ ] Advanced NLP (Transformers for response generation)
- [ ] User authentication & persistent storage
- [ ] Multi-language support (10+ languages)

### Phase 3 (Scale)
- [ ] B2B corporate wellness features
- [ ] HIPAA compliance implementation
- [ ] API for third-party integrations
- [ ] Mobile app (iOS/Android)
- [ ] Wearables integration (Fitbit, Apple Health)
- [ ] Therapist dashboard for professional monitoring

### Phase 4 (Enterprise)
- [ ] White-label solution
- [ ] Advanced analytics & ML predictions
- [ ] Community features (anonymous sharing)
- [ ] Subscription billing system
- [ ] Multi-tenant architecture

## 🐛 Known Limitations

1. **Voice Input**: Currently placeholder, not fully implemented
2. **Quantum Simulation**: Simplified simulation, not real quantum computing
3. **LLM Integration**: Uses template-based responses, not actual LLM API
4. **Persistence**: Data hilang saat refresh (session-based only)
5. **Scalability**: Belum optimized untuk >1000 concurrent users

## 🤝 Support & Feedback

Untuk questions, bug reports, atau feature requests, hubungi: **aryhharyanto@proton.me**

---

**Disclaimer**: Tool ini untuk educational dan self-help purposes. Bukan pengganti terapi profesional. Jika Anda mengalami distress berat atau thoughts of self-harm, segera hubungi profesional mental health atau crisis hotline.

© 2026 Ary HH | Non-Open-Source Project
