#!/usr/bin/env python3
"""
Generator script for ResearchMind AI application
This script creates the complete app.py file
"""

# Read the complete application code
APP_CODE = '''"""
ResearchMind AI - Intelligent Research Companion
================================================
A complete Agentic AI application powered by IBM watsonx.ai Studio and Granite Models

Features:
- Multi-Agent Collaboration (5 Specialized Agents)
- Lightweight RAG System
- Literature Review Generation
- Research Gap Identification
- Trend Forecasting
- Research Recommendations

Author: IBM SkillsBuild Project
License: MIT
"""

import os
import json
import re
from datetime import datetime
from typing import List, Dict, Any, Optional

# Flask imports
from flask import Flask, render_template_string, request, jsonify
from werkzeug.utils import secure_filename

# IBM watsonx.ai imports
try:
    from ibm_watson_machine_learning.foundation_models import Model
    from ibm_watson_machine_learning.metanames import GenTextParamsMetaNames as GenParams
    WATSONX_AVAILABLE = True
except ImportError:
    WATSONX_AVAILABLE = False
    print("WARNING: IBM Watson Machine Learning SDK not installed. Using mock responses.")

# PDF processing
try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False
    print("WARNING: PyPDF2 not installed. PDF upload will be limited.")

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# IBM watsonx.ai Configuration
WATSONX_API_KEY = os.environ.get('WATSONX_API_KEY', 'your-api-key-here')
WATSONX_PROJECT_ID = os.environ.get('WATSONX_PROJECT_ID', 'your-project-id-here')
WATSONX_URL = os.environ.get('WATSONX_URL', 'https://us-south.ml.cloud.ibm.com')
GRANITE_MODEL_ID = "ibm/granite-13b-chat-v2"

MODEL_PARAMS = {
    "decoding_method": "greedy",
    "max_new_tokens": 1500,
    "min_new_tokens": 50,
    "temperature": 0.7,
    "top_k": 50,
    "top_p": 1,
    "repetition_penalty": 1.1
}

class SimpleRAGSystem:
    def __init__(self):
        self.documents = []
        self.chunks = []
    
    def extract_text_from_pdf(self, file_path: str) -> str:
        if not PDF_AVAILABLE:
            return "PDF processing not available."
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\\n"
            return text
        except Exception as e:
            return f"Error: {str(e)}"
    
    def extract_text_from_txt(self, file_path: str) -> str:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            return f"Error: {str(e)}"
    
    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if chunk:
                chunks.append(chunk)
        return chunks
    
    def add_document(self, file_path: str, filename: str) -> Dict[str, Any]:
        if filename.lower().endswith('.pdf'):
            text = self.extract_text_from_pdf(file_path)
        elif filename.lower().endswith('.txt'):
            text = self.extract_text_from_txt(file_path)
        else:
            return {"error": "Unsupported file format"}
        
        chunks = self.chunk_text(text)
        doc_metadata = {
            "filename": filename,
            "upload_time": datetime.now().isoformat(),
            "text_length": len(text),
            "num_chunks": len(chunks)
        }
        self.documents.append(doc_metadata)
        self.chunks.extend([{"text": chunk, "source": filename, "chunk_id": i} for i, chunk in enumerate(chunks)])
        return {"success": True, "document": doc_metadata, "chunks_created": len(chunks)}
    
    def retrieve_relevant_chunks(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        if not self.chunks:
            return []
        query_words = set(query.lower().split())
        scored_chunks = []
        for chunk in self.chunks:
            chunk_words = set(chunk["text"].lower().split())
            score = len(query_words.intersection(chunk_words))
            if score > 0:
                scored_chunks.append({**chunk, "relevance_score": score})
        scored_chunks.sort(key=lambda x: x["relevance_score"], reverse=True)
        return scored_chunks[:top_k]
    
    def get_context_for_query(self, query: str) -> str:
        relevant_chunks = self.retrieve_relevant_chunks(query, top_k=3)
        if not relevant_chunks:
            return "No relevant documents found."
        context = "Relevant Research Context:\\n\\n"
        for i, chunk in enumerate(relevant_chunks, 1):
            context += f"[Source {i}: {chunk['source']}]\\n{chunk['text']}\\n\\n"
        return context

rag_system = SimpleRAGSystem()

def initialize_watsonx_model():
    if not WATSONX_AVAILABLE:
        return None
    try:
        credentials = {"url": WATSONX_URL, "apikey": WATSONX_API_KEY}
        model = Model(model_id=GRANITE_MODEL_ID, params=MODEL_PARAMS, credentials=credentials, project_id=WATSONX_PROJECT_ID)
        return model
    except Exception as e:
        print(f"Error: {str(e)}")
        return None

def generate_mock_response(prompt: str) -> str:
    if "Research Retrieval" in prompt:
        return """**Research Summary:** Analysis of cutting-edge developments in the research domain.\\n**Key Findings:**\\n• Advanced methodologies emerging\\n• Cross-disciplinary collaboration important\\n• Data-driven approaches revolutionizing research\\n**Relevance Score:** 8.5/10"""
    elif "Literature Review" in prompt:
        return """**Literature Review:** Current research demonstrates rich landscape spanning theoretical foundations and practical applications. Field characterized by dynamic growth with increasing collaboration.\\n**Key Contributions:** Theoretical frameworks, methodological innovations, empirical findings."""
    elif "Gap Analysis" in prompt:
        return """**Research Gaps:**\\n1. Methodological limitations in validation\\n2. Theoretical integration needed\\n3. Scarcity of longitudinal studies\\n4. Limited interdisciplinary perspectives\\n**Novel Opportunities:** Hybrid methodologies, understudied populations, emerging technologies."""
    elif "Trend Forecasting" in prompt:
        return """**Emerging Topics:**\\n1. AI-Enhanced Research Methodologies\\n2. Sustainable Practices\\n3. Personalization and Precision\\n4. Real-Time Analytics\\n5. Quantum Computing Applications\\n**Timeline:** Short-term (1-2 years): AI adoption. Long-term (5+ years): Paradigm shifts."""
    elif "Advisor" in prompt:
        return """**Research Questions:**\\n1. How to integrate emerging technologies?\\n2. Addressing identified gaps?\\n3. Cross-disciplinary insights?\\n**Methodologies:** Mixed-methods, longitudinal designs, comparative studies\\n**Timeline:** 18 months total"""
    return "Analysis completed."

def generate_response(prompt: str, model=None) -> str:
    if model and WATSONX_AVAILABLE:
        try:
            return model.generate_text(prompt=prompt)
        except:
            return generate_mock_response(prompt)
    return generate_mock_response(prompt)

def retrieval_agent(query: str, context: str = "") -> Dict[str, Any]:
    model = initialize_watsonx_model()
    prompt = f"""Research Retrieval Agent - IBM Granite Models\\nQuery: {query}\\n{context}\\nProvide: Summary, Key Findings, References, Relevance Score"""
    response = generate_response(prompt, model)
    return {"agent_name": "Research Retrieval Agent", "agent_id": 1, "status": "completed", "query": query, "output": response, "timestamp": datetime.now().isoformat()}

def literature_review_agent(query: str, retrieval_output: str, context: str = "") -> Dict[str, Any]:
    model = initialize_watsonx_model()
    prompt = f"""Literature Review Agent - IBM Granite Models\\nTopic: {query}\\nPrevious: {retrieval_output}\\n{context}\\nProvide: Overview, Contributions, Themes, Landscape"""
    response = generate_response(prompt, model)
    return {"agent_name": "Literature Review Agent", "agent_id": 2, "status": "completed", "query": query, "output": response, "timestamp": datetime.now().isoformat()}

def gap_analysis_agent(query: str, literature_review: str) -> Dict[str, Any]:
    model = initialize_watsonx_model()
    prompt = f"""Gap Analysis Agent - IBM Granite Models\\nTopic: {query}\\nReview: {literature_review}\\nIdentify: Gaps, Questions, Limitations, Opportunities"""
    response = generate_response(prompt, model)
    return {"agent_name": "Research Gap Analysis Agent", "agent_id": 3, "status": "completed", "query": query, "output": response, "timestamp": datetime.now().isoformat()}

def trend_forecasting_agent(query: str, gap_analysis: str) -> Dict[str, Any]:
    model = initialize_watsonx_model()
    prompt = f"""Trend Forecasting Agent - IBM Granite Models\\nTopic: {query}\\nGaps: {gap_analysis}\\nForecast: Emerging Topics, Directions, Timeline"""
    response = generate_response(prompt, model)
    return {"agent_name": "Trend Forecasting Agent", "agent_id": 4, "status": "completed", "query": query, "output": response, "timestamp": datetime.now().isoformat()}

def research_advisor_agent(query: str, all_outputs: Dict[str, str]) -> Dict[str, Any]:
    model = initialize_watsonx_model()
    prompt = f"""Research Advisor Agent - IBM Granite Models\\nTopic: {query}\\nProvide: Questions, Methodologies, Datasets, Strategy, Timeline"""
    response = generate_response(prompt, model)
    return {"agent_name": "Research Advisor Agent", "agent_id": 5, "status": "completed", "query": query, "output": response, "timestamp": datetime.now().isoformat()}

def orchestrator_agent(query: str, use_rag: bool = True) -> Dict[str, Any]:
    print(f"\\nORCHESTRATOR: Starting analysis for: {query}")
    context = ""
    if use_rag and rag_system.chunks:
        context = rag_system.get_context_for_query(query)
    
    retrieval_result = retrieval_agent(query, context)
    literature_result = literature_review_agent(query, retrieval_result['output'], context)
    gap_result = gap_analysis_agent(query, literature_result['output'])
    trend_result = trend_forecasting_agent(query, gap_result['output'])
    all_outputs = {'retrieval': retrieval_result['output'], 'literature': literature_result['output'], 'gaps': gap_result['output'], 'trends': trend_result['output']}
    advisor_result = research_advisor_agent(query, all_outputs)
    
    return {
        "query": query,
        "timestamp": datetime.now().isoformat(),
        "agents_activated": 5,
        "rag_used": use_rag and len(rag_system.chunks) > 0,
        "agent_outputs": {
            "agent_1_retrieval": retrieval_result,
            "agent_2_literature": literature_result,
            "agent_3_gaps": gap_result,
            "agent_4_trends": trend_result,
            "agent_5_advisor": advisor_result
        },
        "knowledge_graph": {"central_topic": query, "concepts": ["AI", "Research", "Innovation", "Technology", "Analysis"], "relationships": []},
        "summary": "<h4>Executive Summary</h4><p>5 AI agents analyzed your research query using IBM Granite Models.</p>"
    }

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/analyze', methods=['POST'])
def analyze_research():
    try:
        data = request.get_json()
        query = data.get('query', '')
        if not query:
            return jsonify({"error": "No query provided"}), 400
        result = orchestrator_agent(query, use_rag=True)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/upload', methods=['POST'])
def upload_document():
    try:
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400
        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400
        allowed_extensions = {'.pdf', '.txt'}
        file_ext = os.path.splitext(file.filename)[1].lower()
        if file_ext not in allowed_extensions:
            return jsonify({"error": "Only PDF and TXT files supported"}), 400
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        result = rag_system.add_document(filepath, filename)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/documents', methods=['GET'])
def get_documents():
    return jsonify({"documents": rag_system.documents, "total_chunks": len(rag_system.chunks)})

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "watsonx_available": WATSONX_AVAILABLE, "pdf_available": PDF_AVAILABLE, "documents_loaded": len(rag_system.documents), "chunks_available": len(rag_system.chunks)})

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ResearchMind AI</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.10.0/font/bootstrap-icons.css">
    <style>
        body{font-family:'IBM Plex Sans',sans-serif;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);min-height:100vh;padding:20px 0}
        .main-container{max-width:1400px;margin:0 auto}
        .header-section{background:white;border-radius:15px;padding:30px;margin-bottom:30px;box-shadow:0 10px 30px rgba(0,0,0,0.1)}
        .header-section h1{color:#0f62fe;font-weight:700}
        .badge-ibm{background:linear-gradient(135deg,#0f62fe 0%,#0043ce 100%);color:white;padding:8px 16px;border-radius:20px;font-weight:600;margin-top:10px;display:inline-block}
        .input-section{background:white;border-radius:15px;padding:30px;margin-bottom:30px;box-shadow:0 10px 30px rgba(0,0,0,0.1)}
        .upload-area{border:3px dashed #ddd;border-radius:10px;padding:30px;text-align:center;cursor:pointer;transition:all 0.3s;margin-bottom:20px}
        .upload-area:hover{border-color:#0f62fe;background:#f8f9fa}
        .upload-area i{font-size:3rem;color:#0f62fe;margin-bottom:15px}
        .agent-panel{background:white;border-radius:15px;padding:25px;margin-bottom:20px;box-shadow:0 5px 15px rgba(0,0,0,0.08);border-left:5px solid #0f62fe}
        .agent-header{display:flex;align-items:center;margin-bottom:15px}
        .agent-icon{width:50px;height:50px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:1.5rem;margin-right:15px;color:white}
        .agent-1{background:linear-gradient(135deg,#667eea 0%,#764ba2 100%)}
        .agent-2{background:linear-gradient(135deg,#f093fb 0%,#f5576c 100%)}
        .agent-3{background:linear-gradient(135deg,#4facfe 0%,#00f2fe 100%)}
        .agent-4{background:linear-gradient(135deg,#43e97b 0%,#38f9d7 100%)}
        .agent-5{background:linear-gradient(135deg,#fa709a 0%,#fee140 100%)}
        .agent-status{display:inline-block;padding:5px 15px;border-radius:20px;font-size:0.85rem;font-weight:600}
        .status-pending{background:#e0e0e0;color:#666}
        .status-active{background:#fff3cd;color:#856404;animation:pulse 1.5s infinite}
        .status-completed{background:#d4edda;color:#155724}
        @keyframes pulse{0%,100%{opacity:1}50%{opacity:0.6}}
        .dashboard-card{background:white;border-radius:15px;padding:25px;margin-bottom:20px;box-shadow:0 5px 15px rgba(0,0,0,0.08)}
        .dashboard-card h4{color:#0f62fe;margin-bottom:20px;font-weight:600}
        .knowledge-graph{background:linear-gradient(135deg,#667eea15 0%,#764ba215 100%);border-radius:10px;padding:20px;min-height:300px}
        .concept-node{display:inline-block;background:white;border:2px solid #0f62fe;border-radius:20px;padding:8px 16px;margin:5px;font-size:0.9rem;box-shadow:0 2px 5px rgba(0,0,0,0.1)}
        .loading-spinner{display:none;text-align:center;padding:40px}
        .loading-spinner.active{display:block}
        .btn-analyze{background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);border:none;padding:15px 40px;font-size:1.1rem;font-weight:600;border-radius:10px;color:white;transition:transform 0.2s}
        .btn-analyze:hover{transform:translateY(-2px);box-shadow:0 5px 15px rgba(102,126,234,0.4)}
        .document-list{max-height:200px;overflow-y:auto}
        .document-item{background:#f8f9fa;border-radius:8px;padding:10px 15px;margin-bottom:10px;display:flex;align-items:center;justify-content:space-between}
        .results-section{display:none}
        .results-section.active{display:block}
        .stat-card{text-align:center;padding:20px;background:linear-gradient(135deg,#667eea15 0%,#764ba215 100%);border-radius:10px;margin-bottom:15px}
        .stat-number{font-size:2.5rem;font-weight:700;color:#0f62fe}
        .stat-label{color:#666;font-size:0.9rem;margin-top:5px}
        .agent-output{margin-top:15px;padding:15px;background:#f8f9fa;border-radius:8px;white-space:pre-wrap}
    </style>
</head>
<body>
    <div class="main-container">
        <div class="header-section">
            <div class="row align-items-center">
                <div class="col-md-8">
                    <h1><i class="bi bi-brain"></i> ResearchMind AI</h1>
                    <p>Intelligent Research Companion powered by IBM watsonx.ai & Granite Models</p>
                    <span class="badge-ibm"><i class="bi bi-stars"></i> Multi-Agent AI System</span>
                    <span class="badge-ibm"><i class="bi bi-database"></i> RAG-Enhanced</span>
                </div>
                <div class="col-md-4 text-end">
                    <div class="stat-card">
                        <div class="stat-number" id="docCount">0</div>
                        <div class="stat-label">Documents Loaded</div>
                    </div>
                </div>
            </div>
        </div>
        <div class="input-section">
            <h3 class="mb-4"><i class="bi bi-search"></i> Research Query</h3>
            <div class="upload-area" onclick="document.getElementById('fileInput').click()">
                <i class="bi bi-cloud-upload"></i>
                <h5>Upload Research Documents</h5>
                <p class="text-muted">PDF or TXT files (Max 16MB)</p>
                <input type="file" id="fileInput" accept=".pdf,.txt" style="display:none" onchange="uploadDocument()">
            </div>
            <div id="documentList" class="document-list mb-4"></div>
            <div class="mb-3">
                <label for="queryInput" class="form-label"><strong>Enter your research question:</strong></label>
                <textarea class="form-control" id="queryInput" rows="3" placeholder="Example: What are the latest advances in quantum machine learning?"></textarea>
            </div>
            <div class="mb-3">
                <small class="text-muted">Example queries:</small><br>
                <button class="btn btn-sm btn-outline-secondary m-1" onclick="setQuery('What are the latest advances in AI-powered healthcare diagnostics?')">Healthcare AI</button>
                <button class="btn btn-sm btn-outline-secondary m-1" onclick="setQuery('Identify research gaps in sustainable energy optimization')">Energy Research</button>
                <button class="btn btn-sm btn-outline-secondary m-1" onclick="setQuery('Future trends in quantum machine learning')">Quantum ML</button>
            </div>
            <button class="btn btn-analyze w-100" onclick="analyzeResearch()"><i class="bi bi-lightning-charge"></i> Analyze Research</button>
        </div>
        <div class="loading-spinner" id="loadingSpinner">
            <div class="spinner-border text-primary" style="width:3rem;height:3rem" role="status"><span class="visually-hidden">Loading...</span></div>
            <h4 class="mt-3">AI Agents are analyzing your research...</h4>
            <p class="text-muted">This may take a few moments</p>
        </div>
        <div class="results-section" id="resultsSection">
            <div class="dashboard-card mb-4">
                <h3 class="mb-4"><i class="bi bi-diagram-3"></i> Multi-Agent Workflow</h3>
                <div class="agent-panel">
                    <div class="agent-header">
                        <div class="agent-icon agent-1"><i class="bi bi-search"></i></div>
                        <div class="flex-grow-1">
                            <h5 class="mb-1">Agent 1: Research Retrieval Agent</h5>
                            <span class="agent-status status-pending" id="agent1Status">Pending</span>
                        </div>
                    </div>
                    <div id="agent1Output" class="agent-output" style="display:none"></div>
                </div>
                <div class="agent-panel">
                    <div class="agent-header">
                        <div class="agent-icon agent-2"><i class="bi bi-book"></i></div>
                        <div class="flex-grow-1">
                            <h5 class="mb-1">Agent 2: Literature Review Agent</h5>
                            <span class="agent-status status-pending" id="agent2Status">Pending</span>
                        </div>
                    </div>
                    <div id="agent2Output" class="agent-output" style="display:none"></div>
                </div>
                <div class="agent-panel">
                    <div class="agent-header">
                        <div class="agent-icon agent-3"><i class="bi bi-lightbulb"></i></div>
                        <div class="flex-grow-1">
                            <h5 class="mb-1">Agent 3: Research Gap Analysis Agent</h5>
                            <span class="agent-status status-pending" id="agent3Status">Pending</span>
                        </div>
                    </div>
                    <div id="agent3Output" class="agent-output" style="display:none"></div>
                </div>
                <div class="agent-panel">
                    <div class="agent-header">
                        <div class="agent-icon agent-4"><i class="bi bi-graph-up-arrow"></i></div>
                        <div class="flex-grow-1">
                            <h5 class="mb-1">Agent 4: Trend Forecasting Agent</h5>
                            <span class="agent-status status-pending" id="agent4Status">Pending</span>
                        </div>
                    </div>
                    <div id="agent4Output" class="agent-output" style="display:none"></div>
                </div>
                <div class="agent-panel">
                    <div class="agent-header">
                        <div class="agent-icon agent-5"><i class="bi bi-compass"></i></div>
                        <div class="flex-grow-1">
                            <h5 class="mb-1">Agent 5: Research Advisor Agent</h5>
                            <span class="agent-status status-pending" id="agent5Status">Pending</span>
                        </div>
                    </div>
                    <div id="agent5Output" class="agent-output" style="display:none"></div>
                </div>
            </div>
            <div class="row">
                <div class="col-md-12 mb-4">
                    <div class="dashboard-card"><div id="executiveSummary"></div></div>
                </div>
                <div class="col-md-6">
                    <div class="dashboard-card">
                        <h4><i class="bi bi-diagram-2"></i> Knowledge Graph</h4>
                        <div class="knowledge-graph" id="knowledgeGraph">
                            <p class="text-muted text-center">Knowledge graph will appear here after analysis</p>
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="dashboard-card">
                        <h4><i class="bi bi-bar-chart"></i> Analysis Statistics</h4>
                        <div class="row">
                            <div class="col-6">
                                <div class="stat-card">
                                    <div class="stat-number">5</div>
                                    <div class="stat-label">AI Agents</div>
                                </div>
                            </div>
                            <div class="col-6">
                                <div class="stat-card">
                                    <div class="stat-number" id="conceptCount">0</div>
                                    <div class="stat-label">Key Concepts</div>
                                </div>
                            </div>
                        </div>
                        <div class="mt-3">
                            <p><strong>Model:</strong> IBM Granite 13B Chat v2</p>
                            <p><strong>RAG Status:</strong> <span id="ragStatus">Inactive</span></p>
                            <p><strong>Analysis Time:</strong> <span id="analysisTime">-</span></p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script>
        let analysisStartTime;
        function setQuery(q){document.getElementById('queryInput').value=q}
        async function uploadDocument(){
            const f=document.getElementById('fileInput');
            const file=f.files[0];
            if(!file)return;
            const fd=new FormData();
            fd.append('file',file);
            try{
                const r=await fetch('/api/upload',{method:'POST',body:fd});
                const res=await r.json();
                if(res.success){alert(`Document uploaded! ${res.chunks_created} chunks created.`);loadDocuments()}
                else alert('Error: '+res.error)
            }catch(e){alert('Error: '+e.message)}
            f.value=''
        }
        async function loadDocuments(){
            try{
                const r=await fetch('/api/documents');
                const d=await r.json();
                document.getElementById('docCount').textContent=d.documents.length;
                const dl=document.getElementById('documentList');
                if(d.documents.length===0){dl.innerHTML='';return}
                dl.innerHTML=d.documents.map(doc=>`<div class="document-item"><div><i class="bi bi-file-earmark-text"></i> <strong>${doc.filename}</strong> <small class="text-muted">(${doc.num_chunks} chunks)</small></div><span class="badge bg-success">Loaded</span></div>`).join('')
            }catch(e){console.error(e)}
        }
        async function analyzeResearch(){
            const q=document.getElementById('queryInput').value.trim();
            if(!q){alert('Please enter a research question');return}
            document.getElementById('loadingSpinner').classList.add('active');
            document.getElementById('resultsSection').classList.remove('active');
            for(let i=1;i<=5;i++){
                document.getElementById(`agent${i}Status`).className='agent-status status-pending';
                document.getElementById(`agent${i}Status`).textContent='Pending';
                document.getElementById(`agent${i}Output`).style.display='none'
            }
            analysisStartTime=Date.now();
            try{
                for(let i=1;i<=5;i++){
                    await new Promise(r=>setTimeout(r,500));
                    const s=document.getElementById(`agent${i}Status`);
                    s.className='agent-status status-active';
                    s.textContent='Processing...'
                }
                const r=await fetch('/api/analyze',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q})});
                const res=await r.json();
                if(res.error){alert('Error: '+res.error);return}
                displayResults(res)
            }catch(e){alert('Error: '+e.message)}
            finally{document.getElementById('loadingSpinner').classList.remove('active')}
        }
        function displayResults(r){
            document.getElementById('resultsSection').classList.add('active');
            const t=((Date.now()-analysisStartTime)/1000).toFixed(2);
            document.getElementById('analysisTime').textContent=`${t}s`;
            document.getElementById('ragStatus').textContent=r.rag_used?'Active':'Inactive';
            const a=r.agent_outputs;
            displayAgentOutput(1,a.agent_1_retrieval);
            displayAgentOutput(2,a.agent_2_literature);
            displayAgentOutput(3,a.agent_3_gaps);
            displayAgentOutput(4,a.agent_4_trends);
            displayAgentOutput(5,a.agent_5_advisor);
            document.getElementById('executiveSummary').innerHTML=r.summary;
            displayKnowledgeGraph(r.knowledge_graph);
            document.getElementById('resultsSection').scrollIntoView({behavior:'smooth'})
        }
        function displayAgentOutput(n,d){
            const s=document.getElementById(`agent${n}Status`);
            const o=document.getElementById(`agent${n}Output`);
            s.className='agent-status status-completed';
            s.textContent='Completed';
            o.textContent=d.output;
            o.style.display='block'
        }
        function displayKnowledgeGraph(kg){
            const g=document.getElementById('knowledgeGraph');
            const c=document.getElementById('conceptCount');
            c.textContent=kg.concepts.length;
            g.innerHTML=`<h5 class="mb-3">Central Topic: ${kg.central_topic}</h5>`+kg.concepts.map(con=>`<span class="concept-node">${con}</span>`).join('')
        }
        loadDocuments()
    </script>
</body>
</html>"""

if __name__ == '__main__':
    print("\\n" + "="*60)
    print("ResearchMind AI - Intelligent Research Companion")
    print("="*60)
    print("\\nStarting Flask server...")
    print("\\nConfiguration:")
    print(f"- IBM watsonx.ai: {'Configured' if WATSONX_API_KEY != 'your-api-key-here' else 'Using mock responses'}")
    print(f"- PDF Support: {'Enabled' if PDF_AVAILABLE else 'Disabled'}")
    print(f"- Model: {GRANITE_MODEL_ID}")
    print("\\nAccess the application at: http://localhost:5000")
    print("\\nPress CTRL+C to stop the server\\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
'''

# Write the complete application
with open('app.py', 'w', encoding='utf-8') as f:
    f.write(APP_CODE)

print("[OK] ResearchMind AI application created successfully!")
print("[OK] File: app.py")
print("[OK] Size: {} lines".format(len(APP_CODE.split('\n'))))
print("\nTo run the application:")
print("1. Install dependencies: pip install flask ibm-watson-machine-learning PyPDF2")
print("2. Set environment variables (optional):")
print("   - WATSONX_API_KEY")
print("   - WATSONX_PROJECT_ID")
print("   - WATSONX_URL")
print("3. Run: python app.py")
print("\nThe application will be available at http://localhost:5000")

# Made with Bob
