# 🚀 ResearchMind AI - Quick Start Guide

## ⚡ 3-Step Setup

### Step 1: Install Dependencies
```bash
pip install flask ibm-watson-machine-learning PyPDF2
```

Or use requirements.txt:
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
```
http://localhost:5000
```

---

## 🎯 First Use

1. **Try Example Queries** - Click any example button
2. **Upload Documents** (Optional) - Drag & drop PDF/TXT files
3. **Click "Analyze Research"** - Watch the 5 AI agents work!

---

## 🔑 IBM watsonx.ai Setup (Optional)

For real IBM Granite Model responses:

### Windows PowerShell:
```powershell
$env:WATSONX_API_KEY="your-api-key"
$env:WATSONX_PROJECT_ID="your-project-id"
```

### Linux/Mac:
```bash
export WATSONX_API_KEY="your-api-key"
export WATSONX_PROJECT_ID="your-project-id"
```

**Note:** Without credentials, the app runs in **demo mode** with mock responses!

---

## 📋 What You'll See

### 5 AI Agents in Action:
1. 🔍 **Research Retrieval Agent** - Finds relevant information
2. 📚 **Literature Review Agent** - Synthesizes research
3. 💡 **Research Gap Analysis Agent** - Identifies opportunities
4. 📈 **Trend Forecasting Agent** - Predicts future directions
5. 🧭 **Research Advisor Agent** - Provides recommendations

### Dashboard Features:
- ✅ Real-time agent workflow visualization
- ✅ Knowledge graph of concepts
- ✅ Executive summary
- ✅ Analysis statistics
- ✅ Detailed agent outputs

---

## 🎓 Perfect For

- **IBM SkillsBuild** demonstrations
- **Hackathons** and competitions
- **Academic projects** and research
- **AI showcases** and presentations
- **Learning** Agentic AI architecture

---

## 🆘 Troubleshooting

**Port already in use?**
```python
# Edit app.py, change last line to:
app.run(debug=True, host='0.0.0.0', port=8080)
```

**Missing packages?**
```bash
pip install flask ibm-watson-machine-learning PyPDF2
```

---

## 📖 Full Documentation

See **README.md** for complete documentation, architecture details, and customization options.

---

**Ready to explore intelligent research with AI agents!** 🎉