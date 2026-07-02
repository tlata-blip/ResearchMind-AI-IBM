# ResearchMind AI - Intelligent Research Companion

A complete **Agentic AI application** powered by **IBM watsonx.ai Studio** and **IBM Granite Models** for intelligent research assistance.

![IBM watsonx.ai](https://img.shields.io/badge/IBM-watsonx.ai-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Flask](https://img.shields.io/badge/Flask-3.0+-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🎯 Project Overview

ResearchMind AI is an intelligent research companion that demonstrates:
- **Multi-Agent AI Architecture** with 5 specialized agents
- **IBM watsonx.ai Studio** integration
- **IBM Granite Models** for reasoning
- **Lightweight RAG System** for document processing
- **Research Intelligence Dashboard** with real-time visualization

Perfect for **IBM SkillsBuild**, **hackathons**, **academic projects**, and **AI showcases**.

---

## 🤖 Agentic AI Architecture

### Five Specialized AI Agents

#### 1️⃣ **Research Retrieval Agent**
- Retrieves and organizes research knowledge
- Extracts key information from documents
- Identifies relevant sources
- Generates research summaries

#### 2️⃣ **Literature Review Agent**
- Generates structured literature reviews
- Compares multiple research papers
- Identifies common themes and patterns
- Highlights agreements and disagreements

#### 3️⃣ **Research Gap Analysis Agent**
- Identifies missing opportunities
- Detects unanswered questions
- Highlights unexplored areas
- Suggests novel research directions

#### 4️⃣ **Trend Forecasting Agent**
- Predicts future research directions
- Analyzes emerging topics
- Forecasts technological developments
- Identifies growth potential areas

#### 5️⃣ **Research Advisor Agent**
- Provides strategic research guidance
- Suggests research questions
- Recommends methodologies
- Creates actionable research plans

### 🎭 Master Orchestrator Agent
Coordinates all specialized agents and generates comprehensive research reports.

---

## ✨ Key Features

### 🔍 Research Intelligence
- **Multi-Agent Collaboration**: 5 AI agents working together
- **Literature Review Generation**: Automated synthesis of research
- **Research Gap Identification**: Discover unexplored opportunities
- **Trend Forecasting**: Predict future research directions
- **Research Recommendations**: Actionable guidance and plans

### 📚 RAG System
- **Document Upload**: PDF and TXT file support
- **Text Extraction**: Automatic content extraction
- **Chunking**: Intelligent text segmentation
- **Retrieval**: Context-aware document search
- **Integration**: Seamless agent collaboration

### 🎨 Professional Dashboard
- **Agent Visualization**: Real-time workflow display
- **Knowledge Graph**: Visual concept relationships
- **Statistics Panel**: Analysis metrics
- **Executive Summary**: Comprehensive insights
- **Responsive Design**: Modern Bootstrap 5 UI

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone or download the project**
```bash
cd ai-agents-collection
```

2. **Install dependencies**
```bash
pip install flask ibm-watson-machine-learning PyPDF2
```

3. **Set environment variables (Optional)**

For real IBM watsonx.ai integration:
```bash
# Windows PowerShell
$env:WATSONX_API_KEY="your-api-key-here"
$env:WATSONX_PROJECT_ID="your-project-id-here"
$env:WATSONX_URL="https://us-south.ml.cloud.ibm.com"

# Linux/Mac
export WATSONX_API_KEY="your-api-key-here"
export WATSONX_PROJECT_ID="your-project-id-here"
export WATSONX_URL="https://us-south.ml.cloud.ibm.com"
```

4. **Run the application**
```bash
python app.py
```

5. **Access the application**
Open your browser and navigate to:
```
http://localhost:5000
```

---

## 📖 Usage Guide

### 1. Upload Research Documents (Optional)
- Click the upload area
- Select PDF or TXT files
- Documents are processed and chunked automatically
- RAG system becomes active

### 2. Enter Research Query
Type your research question, for example:
- "What are the latest advances in AI-powered healthcare diagnostics?"
- "Identify research gaps in sustainable energy optimization"
- "Future trends in quantum machine learning"

### 3. Analyze Research
- Click "Analyze Research" button
- Watch agents activate sequentially
- View real-time processing status
- Explore comprehensive results

### 4. Review Results
- **Agent Outputs**: Detailed analysis from each agent
- **Executive Summary**: High-level insights
- **Knowledge Graph**: Visual concept map
- **Statistics**: Analysis metrics

---

## 🏗️ Architecture

### Technology Stack
- **Backend**: Python Flask
- **AI Engine**: IBM watsonx.ai Studio
- **AI Models**: IBM Granite 13B Chat v2
- **Frontend**: Bootstrap 5, JavaScript
- **Document Processing**: PyPDF2
- **RAG System**: Custom lightweight implementation

### File Structure
```
ai-agents-collection/
├── app.py                 # Main application (single file)
├── build_app.py          # Generator script
├── README.md             # This file
├── uploads/              # Document storage (auto-created)
└── requirements.txt      # Dependencies (optional)
```

### API Endpoints
- `GET /` - Main application interface
- `POST /api/analyze` - Research analysis endpoint
- `POST /api/upload` - Document upload endpoint
- `GET /api/documents` - List uploaded documents
- `GET /api/health` - Health check endpoint

---

## 🔧 Configuration

### IBM watsonx.ai Setup

1. **Get API Credentials**
   - Sign up at [IBM Cloud](https://cloud.ibm.com/)
   - Create a watsonx.ai instance
   - Generate API key and project ID

2. **Configure Environment**
   - Set `WATSONX_API_KEY`
   - Set `WATSONX_PROJECT_ID`
   - Set `WATSONX_URL` (optional)

3. **Model Selection**
   - Default: `ibm/granite-13b-chat-v2`
   - Modify `GRANITE_MODEL_ID` in app.py for other models

### Mock Mode
If IBM watsonx.ai credentials are not configured, the application runs in **mock mode** with demonstration responses. Perfect for testing and showcasing the architecture!

---

## 🎓 Educational Use

### IBM SkillsBuild
- Demonstrates IBM watsonx.ai integration
- Shows Granite Models capabilities
- Illustrates Agentic AI architecture
- Provides hands-on learning experience

### Hackathons
- Complete working prototype
- Professional UI/UX
- Extensible architecture
- Ready for customization

### Academic Projects
- Research methodology demonstration
- AI agent collaboration showcase
- RAG system implementation
- Full documentation included

---

## 🌟 Features Demonstration

### Multi-Agent Workflow
```
User Query → Orchestrator Agent
    ↓
Agent 1: Research Retrieval
    ↓
Agent 2: Literature Review
    ↓
Agent 3: Gap Analysis
    ↓
Agent 4: Trend Forecasting
    ↓
Agent 5: Research Advisor
    ↓
Comprehensive Research Report
```

### RAG System Flow
```
Document Upload → Text Extraction → Chunking
    ↓
Embedding & Storage
    ↓
Query → Retrieval → Context
    ↓
Agent Processing → Enhanced Results
```

---

## 🛠️ Customization

### Adding New Agents
```python
def custom_agent(query: str, context: str) -> Dict[str, Any]:
    model = initialize_watsonx_model()
    prompt = f"Your custom prompt: {query}"
    response = generate_response(prompt, model)
    return {
        "agent_name": "Custom Agent",
        "agent_id": 6,
        "status": "completed",
        "output": response
    }
```

### Modifying Model Parameters
```python
MODEL_PARAMS = {
    "decoding_method": "greedy",
    "max_new_tokens": 2000,  # Increase for longer responses
    "temperature": 0.8,       # Adjust creativity
    "top_k": 50,
    "top_p": 1
}
```

---

## 📊 Performance

- **Response Time**: 2-5 seconds per agent (mock mode)
- **Document Processing**: ~1 second per MB
- **Concurrent Users**: Supports multiple simultaneous requests
- **Scalability**: Easily deployable to cloud platforms

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: "IBM Watson ML SDK not installed"
```bash
pip install ibm-watson-machine-learning
```

**Issue**: "PDF processing not available"
```bash
pip install PyPDF2
```

**Issue**: Port 5000 already in use
```python
# Modify in app.py
app.run(debug=True, host='0.0.0.0', port=8080)
```

---

## 📝 Requirements

### Python Packages
```txt
flask>=3.0.0
ibm-watson-machine-learning>=1.0.0
PyPDF2>=3.0.0
werkzeug>=3.0.0
```

### System Requirements
- **OS**: Windows, Linux, macOS
- **RAM**: 2GB minimum
- **Storage**: 100MB for application
- **Network**: Internet connection for IBM watsonx.ai

---

## 🤝 Contributing

Contributions are welcome! Areas for enhancement:
- Additional AI agents
- More document formats
- Advanced RAG techniques
- Enhanced visualizations
- Performance optimizations

---

## 📄 License

MIT License - Free for educational and commercial use

---

## 🙏 Acknowledgments

- **IBM watsonx.ai** for AI infrastructure
- **IBM Granite Models** for reasoning capabilities
- **Flask** for web framework
- **Bootstrap** for UI components

---

## 📞 Support

For questions or issues:
- Review the documentation above
- Check the troubleshooting section
- Examine the code comments in app.py

---

## 🎯 Project Goals Achieved

✅ **IBM watsonx.ai Studio Integration**
✅ **IBM Granite Models Implementation**
✅ **Agentic AI Architecture**
✅ **Multi-Agent Collaboration**
✅ **RAG-based Research Retrieval**
✅ **Literature Review Generation**
✅ **Research Gap Identification**
✅ **Trend Forecasting**
✅ **Research Recommendations**
✅ **Professional Dashboard**
✅ **Agent Visualization**
✅ **Single-File Application**
✅ **Comprehensive Documentation**

---

## 🚀 Next Steps

1. **Run the application**: `python app.py`
2. **Explore the interface**: Upload documents and ask questions
3. **Customize agents**: Modify prompts and behaviors
4. **Deploy to cloud**: Host on IBM Cloud, AWS, or Azure
5. **Extend functionality**: Add more agents and features

---

**Built with ❤️ for IBM SkillsBuild and the AI Community**

*ResearchMind AI - Empowering Research Through Intelligent AI Agents*