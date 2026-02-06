# 🚀 Quick Start Guide

## Humane AI Mental Health Companion Optimizer

### For First-Time Users

Follow these steps to get started quickly:

## Step 1: Installation

### Option A: Using Setup Scripts (Recommended)

**For Mac/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

**For Windows:**
```cmd
setup.bat
```

### Option B: Manual Installation

1. **Install Python** (3.9 or higher)
   - Download from: https://www.python.org/downloads/

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Step 2: Run the Application

```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## Step 3: First Session

### Initial Setup (Sidebar)

1. **Choose Language**: Indonesia atau English
2. **Enter Name**: Default adalah "Anonymous" (opsional)
3. **Select Goals**: Pilih 1 atau lebih goals
   - Anxiety Reduction
   - Stress Management
   - Habit Building
   - Mood Improvement
   - Sleep Quality

4. **Set Sensitivity Level**: Mild, Moderate, atau Severe
5. **Configure Ethics Settings**:
   - Bias Threshold: 0.05 (default)
   - Minimum Humane Score: 80%

6. **Set Quantum Parameters**:
   - Entanglement Rate: 0.5 (balanced)
   - Lower = more stable, Higher = more adaptive

### Using the Chatbot (Tab 1)

1. Type your feelings in the text area:
   ```
   Example: "Saya merasa cemas dengan deadline pekerjaan"
   ```

2. Click **Submit** button

3. Review the AI response with:
   - CBT-based therapeutic guidance
   - Humane Score (should be >80%)
   - Risk Score (should be <0.7)
   - Bias Status (should be Clean)

4. If Risk Score is high (>0.7), you'll see an alert with crisis hotline information

### Track Your Progress (Tab 2)

1. View **Anxiety Level Over Time** chart
2. See **Humane Score Trend**
3. Check **Progress Summary** metrics:
   - Total Sessions
   - Anxiety Reduction %
   - Learning Type (Single/Double-Loop)

### Download Resources (Tab 4)

1. Choose a template (e.g., "CBT Thought Record")
2. Click **Download PDF** to get your template
3. Click **Download Progress Report** for comprehensive summary

### Run Simulations (Tab 5)

1. Adjust scenario parameters:
   - Goals
   - Sensitivity Level
   - Quantum Entanglement
   - Number of Sessions

2. Click **Run Simulation**

3. Review projected results:
   - Anxiety Reduction projection
   - Average Humane Score
   - Time Investment
   - Recommendations

## Step 4: Export Your Data

### From Analytics Dashboard (Tab 6)

1. Click **Export to Excel** untuk data terstruktur
2. Click **Export to CSV** untuk data mentah

Files include:
- Session timestamps
- Humane scores
- Risk scores
- Bias audit results

## Common Use Cases

### Use Case 1: Daily Check-In
1. Open app
2. Go to Chatbot tab
3. Write daily feelings
4. Review response and risk score
5. Track progress weekly

### Use Case 2: Progress Review
1. Complete 5+ sessions
2. Go to Progress Tracker tab
3. Review anxiety reduction chart
4. Check if double-loop learning detected
5. Download progress report

### Use Case 3: Optimize Your Approach
1. Go to What-If Scenarios tab
2. Try different parameter combinations
3. Compare projected results
4. Implement optimal configuration

## ⚠️ Important Reminders

### This Tool is NOT:
- ❌ A replacement for professional therapy
- ❌ A diagnostic tool
- ❌ Emergency mental health service

### This Tool IS:
- ✅ Self-help support companion
- ✅ CBT practice tool
- ✅ Progress tracking system
- ✅ Educational resource

### When to Seek Professional Help

Contact a mental health professional if:
- Risk Score consistently >0.7
- You have thoughts of self-harm
- Symptoms worsen despite sessions
- You need medication evaluation

**Crisis Hotlines:**
- Indonesia: 119 ext 8
- WhatsApp: +62 811-1122-0011

## Tips for Best Results

1. **Be Consistent**: Use daily or at least 3x per week
2. **Be Honest**: Authentic input = better responses
3. **Track Progress**: Review charts weekly
4. **Download Templates**: Use for offline journaling
5. **Set Realistic Goals**: Start with 1-2 goals
6. **Adjust Parameters**: Fine-tune based on your needs

## Troubleshooting

### App won't start?
- Check Python version: `python --version` (should be 3.9+)
- Reinstall dependencies: `pip install -r requirements.txt`
- Try: `streamlit run app.py --server.port 8502`

### No data showing?
- Complete at least 1 chatbot session first
- Data resets when browser refreshes (session-based storage)

### Charts not displaying?
- Make sure matplotlib is installed
- Check console for errors
- Refresh the page

### High Risk Score?
- This indicates need for professional support
- Follow escalation recommendations
- Contact crisis hotlines if needed

## Next Steps

After getting comfortable with basics:

1. **Explore All Tabs**: Each has unique features
2. **Try What-If Scenarios**: Optimize your approach
3. **Download Reports**: Track long-term progress
4. **Provide Feedback**: Email aryhharyanto@proton.me

## Support

For questions or issues:
- Email: aryhharyanto@proton.me
- Include: Error message, screenshots, steps to reproduce

---

**Ready to start?** Run `streamlit run app.py` and begin your mental health journey! 🧠✨
