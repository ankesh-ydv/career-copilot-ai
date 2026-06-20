# Architecture Design Document - Career Copilot AI (Final Revision)

This document details the updated system design, agent interactions, security safeguards, and evaluation strategies for the Career Copilot AI platform.

---

## 🗺️ Architectural Overview

Career Copilot AI is coordinated by an **OrchestratorAgent** that supervises the state, coordinates tasks, handles exceptions, and routes execution through the multi-agent graph.
To ensure student privacy, the `OrchestratorAgent` delegates first to the local `PiiRedactor` before executing any LLM agent modules.

```mermaid
graph TD
    A[User / Streamlit UI] -->|1. Submit Job & Resume| OA[OrchestratorAgent - System Manager]
    
    subgraph Execution Loop
        OA -->|2. Invoke Local Scrub| PR[PiiRedactor]
        PR -->|3. Sanitized Text| SG[SecurityGuardAgent]
        
        SG -->|4a. Unsafe| Alert[Return Security Violation]
        SG -->|4b. Safe| RA[ResumeAnalysisAgent]
        
        RA -->|5. Parsed Resume| JA[JobAnalysisAgent]
        JA -->|6. Parsed Job| ATS[ATSScoringAgent]
        
        ATS -->|7. Scores| MI[MarketIntelligenceAgent]
        MI -.->|MCP Tools| MCP[skills/mcp_client.py]
        
        MI -->|8. Market Data| Gap[CareerGapAgent]
        Gap -->|9. Mismatch Vector| RM[CareerRoadmapAgent]
        
        RM -->|10. 4-Week Plan| CL[CoverLetterAgent]
        CL -->|11. Tailored Cover Letter| IP[InterviewPrepAgent]
        IP -->|12. Custom Interview Rubrics| OA
    end
    
    OA -->|13. Local De-Redaction| Out[Restore original PII]
    Out -->|14. Render Output| A
```

---

## 1. The OrchestratorAgent (System Controller)
*   **File**: `agents/orchestrator.py`
*   **Responsibilities**:
    - Manage session state, execution telemetry, and pipeline logs.
    - Run the programmatic validation flow.
    - Coordinate the execution of sub-agents (`SecurityGuard`, `ResumeAnalysis`, etc.).
    - Catch failures gracefully (e.g., LLM rate limits, invalid formats) and return fallback structures.
    - Perform final post-processing de-redaction client-side.

---

## 2. ADK Multi-Agent System Workflow Sequence

Under supervision of the `OrchestratorAgent`, the execution follows this sequential checklist:

1.  **OrchestratorAgent Ingestion**: Accepts raw candidate resume and target job description.
2.  **PiiRedactor (Local)**: Sanitizes PII.
3.  **SecurityGuardAgent (LLM)**: Scans for prompt injection/jailbreak/malicious payload. Halts graph if flagged.
4.  **ResumeAnalysisAgent (LLM)**: Structural parsing of candidate qualifications.
5.  **JobAnalysisAgent (LLM)**: Structural parsing of job description details.
6.  **ATSScoringAgent (LLM)**: Match calculation (0-100), keyword gaps.
7.  **MarketIntelligenceAgent (LLM + MCP)**: Inject market demand benchmarks and salary details.
8.  **CareerGapAgent (LLM)**: Synthesis of qualification delta.
9.  **CareerRoadmapAgent (LLM)**: Construct a 4-week learning path.
10. **CoverLetterAgent (LLM)**: Write targeted draft letter.
11. **InterviewPrepAgent (LLM)**: Design scenario interview rubrics.
12. **PII Restoration**: Orchestrator restores contact fields for presentation.
13. **Dashboard Render**: Renders output tabs.

---

## 3. Detailed Agent Specifications & Pydantic Schemas

### A. OrchestratorAgent
*   **Schema**:
    ```python
    class OrchestratorWorkflowOutput(BaseModel):
        session_id: str
        status: str  # success, security_halt, error
        error_message: Optional[str]
        redaction_mappings_count: int
        security_scan: Optional[SecurityScanOutput]
        resume_analysis: Optional[ResumeAnalysisOutput]
        job_analysis: Optional[JobAnalysisOutput]
        ats_scoring: Optional[ATSScoringOutput]
        market_intelligence: Optional[MarketIntelligenceOutput]
        career_gap: Optional[CareerGapOutput]
        career_roadmap: Optional[CareerRoadmapOutput]
        cover_letter: Optional[CoverLetterOutput]
        interview_prep: Optional[InterviewPrepOutput]
    ```

### B. SecurityGuardAgent
*   **File**: `agents/security_guard.py`
*   **Schema**:
    ```python
    class SecurityScanOutput(BaseModel):
        safe: bool
        risk_level: str  # Low, Medium, High
        detected_issues: List[str]
    ```

### C. ResumeAnalysisAgent
*   **File**: `agents/resume_analysis.py`
*   **Schema**:
    ```python
    class EducationItem(BaseModel):
        degree: str
        major: str
        institution: str
        graduation_year: str

    class ProjectItem(BaseModel):
        title: str
        description: str
        technologies: List[str]

    class ExperienceItem(BaseModel):
        role: str
        company: str
        duration: str
        description: List[str]

    class ResumeAnalysisOutput(BaseModel):
        education: List[EducationItem]
        skills: List[str]
        projects: List[ProjectItem]
        experience: List[ExperienceItem]
        certifications: List[str]
    ```

### D. JobAnalysisAgent
*   **File**: `agents/job_analysis.py`
*   **Schema**:
    ```python
    class JobAnalysisOutput(BaseModel):
        job_title: str
        hard_skills: List[str]
        soft_skills: List[str]
        experience_level: str
        responsibilities: List[str]
        keywords: List[str]
    ```

### E. ATSScoringAgent
*   **File**: `agents/ats_scoring.py`
*   **Schema**:
    ```python
    class ATSScoringOutput(BaseModel):
        ats_score: int
        matched_keywords: List[str]
        missing_keywords: List[str]
        recommendations: List[str]
    ```

### F. MarketIntelligenceAgent
*   **File**: `agents/market_intelligence.py`
*   **Schema**:
    ```python
    class MarketIntelligenceOutput(BaseModel):
        trending_skills: List[str]
        recommended_certifications: List[str]
        salary_range: str
    ```

### G. CareerGapAgent
*   **File**: `agents/career_gap.py`
*   **Schema**:
    ```python
    class CareerGapOutput(BaseModel):
        missing_skills: List[str]
        missing_experience_areas: List[str]
        gap_severity: str
        summary: str
    ```

### H. CareerRoadmapAgent
*   **File**: `agents/career_roadmap.py`
*   **Schema**:
    ```python
    class WeeklyPlan(BaseModel):
        week: int
        focus: str
        action_items: List[str]
        resources_or_projects: List[str]

    class CareerRoadmapOutput(BaseModel):
        target_role: str
        overall_strategy: str
        roadmap: List[WeeklyPlan]
    ```

### I. CoverLetterAgent
*   **File**: `agents/cover_letter.py`
*   **Schema**:
    ```python
    class CoverLetterOutput(BaseModel):
        cover_letter_draft: str
        key_highlights_addressed: List[str]
    ```

### J. InterviewPrepAgent
*   **File**: `agents/interview_prep.py`
*   **Schema**:
    ```python
    class InterviewQuestion(BaseModel):
        id: int
        type: str
        question: str
        intent: str
        key_evaluation_rubric: List[str]
        sample_answer_tip: str

    class InterviewPrepOutput(BaseModel):
        questions: List[InterviewQuestion]
    ```

---

## 4. Evaluation Framework
Located in `evaluation/`, containing benchmark tests:
1.  **security_tests.json**: Injection attacks and security screening check.
2.  **ats_tests.json**: ATS grading correctness verification.
3.  **roadmap_tests.json**: Weekly career milestones structure verification.
4.  **interview_tests.json**: Recruiter rubric consistency checks.
