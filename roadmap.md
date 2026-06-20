# Development Roadmap - Career Copilot AI

This roadmap defines the phases of development, testing, and submission readiness for Career Copilot AI as a Kaggle Capstone project.

---

## 📅 Roadmap Overview

```
Phase 1: Setup & Scaffold  ──►  Phase 2: Security & UI  ──►  Phase 3: Agents & Skills  ──►  Phase 4: MCP Client  ──►  Phase 5: Evaluation & Launch
      (COMPLETED)                  (In Progress)                 (Scheduled)                  (Scheduled)                 (Scheduled)
```

---

## Phase 1: Project Scaffolding & Architecture (Current Phase)
- [x] Create project modular structure (`agents/`, `skills/`, `security/`, `evaluation/`, `assets/`, `docs/`)
- [x] Outline design architecture and integration hooks (`architecture.md`, `README.md`)
- [x] Set up dependency specifications (`requirements.txt`)
- [x] Define Kaggle Capstone submission skeletons (`docs/`)

---

## Phase 2: Security Layer & Streamlit UI (Milestone 1)
- [ ] **Security Redactor Implementation**:
  - Code regex patterns for standard global email addresses.
  - Implement phone number parsing using `phonenumbers` to catch local and international phone number variations.
  - Create test assertions in `tests/test_redactor.py` verifying 100% redaction.
- [ ] **Streamlit Interface Development**:
  - Build file upload widgets for Resume (PDF/TXT) and Job Descriptions (TXT/Markdown).
  - Design visual dashboard tabs for: "ATS Comparison", "Cover Letter Draft", and "Interview Practice Panel".
  - Integrate visual settings like API configuration and Redaction toggle switches.

---

## Phase 3: ADK Multi-Agent System & Agent Skills (Milestone 2)
- [ ] **Agent Implementations**:
  - Define custom agents in `agents/` using the `google-adk` framework.
  - Set instructions, temperature configs, and Gemini model targets (`gemini-2.5-flash`).
- [ ] **Day 3 Agent Skills integration**:
  - Implement parsing utilities to load and execute `SKILL.md` rules inside agents.
  - Standardize JSON input/output schemas for all skills: `resume_review`, `ats_scoring`, `cover_letter`, and `interview_prep`.
- [ ] **Orchestration Workflow**:
  - Define the Graph structure in `agents/workflow.py`.
  - Connect agent output channels to succeeding agents (e.g., Job Analysis -> ATS Scoring, Resume Analysis -> ATS Scoring).

---

## Phase 4: MCP Integration & External Tools (Milestone 3)
- [ ] **MCP Client Setup**:
  - Code the connection harness in `skills/mcp_client.py`.
  - Enable agents to request dynamic schema tools from an MCP server.
- [ ] **Mock MCP Server (Testing)**:
  - Configure a local mock MCP server simulating job boards or salary benchmark databases.
  - Validate that the Job Analysis Agent can query this MCP server to enrich job descriptions with industry salary insights.

---

## Phase 5: Evaluation, Benchmarking & Submission (Milestone 4)
- [ ] **Evaluation Harness Setup**:
  - Build benchmarking scripts using datasets in `evaluation/datasets/`.
  - Create scoring engines to parse outputs against expectations in `evaluation/test_cases.json`.
- [ ] **Quantitative Benchmarks**:
  - Assess quality, safety (PII leakage check), and coherence of generated cover letters and interview prep guides.
- [ ] **Kaggle Deliverables Prep**:
  - Finalize the video demonstration script in `docs/demo_script.md`.
  - Record and link the video demo, and verify points in `docs/judging_mapping.md`.
