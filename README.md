# Career Copilot AI - Kaggle Capstone Project

**Track:** Agents for Business  
**Goal:** Help students improve job applications through an intelligent, secure, and evaluation-guided multi-agent system.

Career Copilot AI leverages the **Google Agent Development Kit (ADK)**, Gemini models, and Streamlit to orchestrate a team of specialized agents that analyze job descriptions, review resumes, compute ATS compatibility scores, draft tailored cover letters, and generate personalized interview questions. A built-in security layer ensures candidate privacy by automatically redacting PII (emails and phone numbers) before any data is sent to external LLMs.

---

## 🌟 Key Features

1. **Multi-Agent Orchestration**: Powered by Google ADK with a robust graph-based workflow layout.
2. **Day 3 Agent Skills Pattern**: Modular, structured skill templates defining clear inputs, instructions, and schemas.
3. **Model Context Protocol (MCP) Integration**: Extensible connector skeleton for fetching real-time market data or interacting with external enterprise platforms.
4. **Security Privacy Layer**: Custom local pre-processing regex rules to sanitize and redact phone numbers and email addresses.
5. **Continuous Evaluation**: Quantitative benchmarking via a test suite and an evaluation dataset (`test_cases.json`).

---

## 📂 Project Structure

```text
career-copilot-ai/
├── agents/             # Google ADK agent specifications and orchestration workflows
│   ├── job_analysis.py
│   ├── resume_analysis.py
│   ├── ats_scoring.py
│   ├── cover_letter.py
│   ├── interview_prep.py
│   └── workflow.py     # Main graph workflow connecting all agents
├── skills/             # Custom modular agent capabilities (Day 3 Pattern)
│   ├── mcp_client.py   # MCP interface connector
│   ├── resume_review/
│   │   └── SKILL.md    # Detailed skill specification
│   ├── ats_scoring/
│   │   └── SKILL.md
│   ├── interview_prep/
│   │   └── SKILL.md
│   └── cover_letter/
│       └── SKILL.md
├── security/           # Sanitization and redaction middleware
│   └── redactor.py
├── frontend/           # Streamlit Web App interface
│   └── app.py
├── evaluation/         # Benchmark suites and test cases
│   ├── datasets/       # Input resumes and jobs
│   └── test_cases.json # Expected outputs for validation
├── assets/             # Demo screenshots and architecture diagrams
├── docs/               # Kaggle Capstone deliverables
│   ├── pitch.md
│   ├── demo_script.md
│   └── judging_mapping.md
├── tests/              # Pytest unit tests for components
│   └── test_redactor.py
├── requirements.txt    # Project dependencies
├── architecture.md     # Detailed design, contracts, and flowcharts
├── roadmap.md          # Multi-stage release roadmap
└── .env.example        # Environment variables configuration template
```

---

## 🚀 Quickstart Guide

### 1. Prerequisites
- Python 3.10+
- A Google Gemini API Key

### 2. Installation
```bash
# Clone the repository (or navigate to workspace)
cd career-copilot-ai

# Create a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
PORT=8501
```

### 4. Running the Application
```bash
# Run Streamlit Frontend Dashboard
streamlit run frontend/app.py
```

### 5. Running Tests & Evaluations
```bash
# Execute unit tests
pytest tests/
```

---

## 🏆 Kaggle Capstone Documents
Refer to the `docs/` folder for Kaggle submission materials:
- [Pitch Presentation Guide](file:///e:/ai-agents-course/career-copilot-ai/docs/pitch.md)
- [Video Demo Script](file:///e:/ai-agents-course/career-copilot-ai/docs/demo_script.md)
- [Judging Criteria Alignment](file:///e:/ai-agents-course/career-copilot-ai/docs/judging_mapping.md)
