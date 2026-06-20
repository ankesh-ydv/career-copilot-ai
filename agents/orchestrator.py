import uuid
import json
import os
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field

from security.redactor import PiiRedactor
from .security_guard import SecurityGuardAgent, SecurityScanOutput
from .resume_analysis import ResumeAnalysisAgent, ResumeAnalysisOutput
from .job_analysis import JobAnalysisAgent, JobAnalysisOutput
from .ats_scoring import ATSScoringAgent, ATSScoringOutput
from .market_intelligence import MarketIntelligenceAgent, MarketIntelligenceOutput
from .career_gap import CareerGapAgent, CareerGapOutput
from .career_roadmap import CareerRoadmapAgent, CareerRoadmapOutput
from .cover_letter import CoverLetterAgent, CoverLetterOutput
from .interview_prep import InterviewPrepAgent, InterviewPrepOutput

class OrchestratorWorkflowOutput(BaseModel):
    """
    Pydantic schema representing the full final consolidated result of the optimization pipeline.
    """
    session_id: str = Field(description="Unique session/run identifier")
    status: str = Field(description="Pipeline status: 'success', 'security_halt', or 'error'")
    error_message: Optional[str] = Field(default=None, description="Detailed error message if the pipeline failed")
    redaction_mappings_count: int = Field(description="Number of PII parameters redacted locally")
    security_scan: Optional[SecurityScanOutput] = Field(default=None, description="Output of the security screening agent")
    resume_analysis: Optional[ResumeAnalysisOutput] = Field(default=None, description="Parsed candidate resume details")
    job_analysis: Optional[JobAnalysisOutput] = Field(default=None, description="Parsed job details")
    ats_scoring: Optional[ATSScoringOutput] = Field(default=None, description="ATS match grading and recommendations")
    market_intelligence: Optional[MarketIntelligenceOutput] = Field(default=None, description="Real-time salary and technical benchmarks")
    career_gap: Optional[CareerGapOutput] = Field(default=None, description="Detailed skills mismatch parameters")
    career_roadmap: Optional[CareerRoadmapOutput] = Field(default=None, description="The 4-week step-by-step career timeline")
    cover_letter: Optional[CoverLetterOutput] = Field(default=None, description="Tailored candidate cover letter draft")
    interview_prep: Optional[InterviewPrepOutput] = Field(default=None, description="Targeted mock interview questions and keys")

class OrchestratorAgent:
    """
    OrchestratorAgent acts as the workflow supervisor. It sanitizes input texts, coordinates
    state handoff, captures logging traces, handles security halts, and restores redacted variables.
    """
    def __init__(self, model_name: str = "gemini-2.5-flash"):
        self.model_name = model_name
        self.redactor = PiiRedactor()
        self.security_agent = SecurityGuardAgent(model_name)
        self.resume_agent = ResumeAnalysisAgent(model_name)
        self.job_agent = JobAnalysisAgent(model_name)
        self.ats_agent = ATSScoringAgent(model_name)
        self.market_agent = MarketIntelligenceAgent(model_name)
        self.gap_agent = CareerGapAgent(model_name)
        self.roadmap_agent = CareerRoadmapAgent(model_name)
        self.cover_agent = CoverLetterAgent(model_name)
        self.interview_agent = InterviewPrepAgent(model_name)

    def run_optimization(self, raw_resume: str, raw_job_description: str) -> OrchestratorWorkflowOutput:
        """
        Executes the secure multi-agent candidate improvement workflow.
        
        Args:
            raw_resume (str): Unsanitized raw candidate resume text.
            raw_job_description (str): Unsanitized raw target job description.
            
        Returns:
            OrchestratorWorkflowOutput: Combined optimization pipeline response.
        """
        session_id = str(uuid.uuid4())
        trace_data: Dict[str, Any] = {"session_id": session_id, "steps": []}
        
        # Paths for automatic tracing and reporting
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        traces_dir = os.path.join(base_dir, "artifacts", "traces")
        reports_dir = os.path.join(base_dir, "artifacts", "reports")
        
        os.makedirs(traces_dir, exist_ok=True)
        os.makedirs(reports_dir, exist_ok=True)

        try:
            # Step 1: Local PII Redaction
            redacted_resume, resume_mappings = self.redactor.redact(raw_resume)
            redacted_job, job_mappings = self.redactor.redact(raw_job_description)
            mappings_count = len(resume_mappings) + len(job_mappings)
            
            trace_data["steps"].append({
                "step": "PII_Redaction",
                "status": "success",
                "mappings_count": mappings_count
            })

            # Step 2: Security Screening Scan
            # Combine texts for the security guard check
            combined_sanitized = f"Resume:\n{redacted_resume}\n\nJob:\n{redacted_job}"
            security_result = self.security_agent.scan(combined_sanitized)
            
            trace_data["steps"].append({
                "step": "Security_Guard_Scan",
                "status": "success",
                "result": security_result.model_dump()
            })

            # Security Halt Logic
            if not security_result.safe:
                output = OrchestratorWorkflowOutput(
                    session_id=session_id,
                    status="security_halt",
                    error_message=f"Workflow halted: Security concerns detected: {', '.join(security_result.detected_issues)}",
                    redaction_mappings_count=mappings_count,
                    security_scan=security_result
                )
                self._save_telemetry(session_id, trace_data, output, traces_dir, reports_dir)
                return output

            # Step 3: Resume Parsing & Job Analysis
            resume_profile = self.resume_agent.analyze(redacted_resume)
            job_profile = self.job_agent.analyze(redacted_job)
            
            trace_data["steps"].append({
                "step": "Resume_Analysis",
                "status": "success",
                "result": resume_profile.model_dump()
            })
            trace_data["steps"].append({
                "step": "Job_Analysis",
                "status": "success",
                "result": job_profile.model_dump()
            })

            # Step 4: ATS Matching Compare
            ats_insights = self.ats_agent.score(resume_profile, job_profile)
            
            trace_data["steps"].append({
                "step": "ATS_Scoring",
                "status": "success",
                "result": ats_insights.model_dump()
            })

            # Step 5: Market Intelligence querying MCP
            market_intel = self.market_agent.fetch_intelligence(job_profile.job_title)
            
            trace_data["steps"].append({
                "step": "Market_Intelligence",
                "status": "success",
                "result": market_intel.model_dump()
            })

            # Step 6: Gap Analysis
            gap_analysis = self.gap_agent.analyze_gaps(resume_profile, job_profile, market_intel)
            
            trace_data["steps"].append({
                "step": "Career_Gap_Analysis",
                "status": "success",
                "result": gap_analysis.model_dump()
            })

            # Step 7: 4-Week Roadmap Creation
            roadmap = self.roadmap_agent.generate_roadmap(job_profile.job_title, gap_analysis)
            
            trace_data["steps"].append({
                "step": "Career_Roadmap",
                "status": "success",
                "result": roadmap.model_dump()
            })

            # Step 8: Cover Letter Synthesis
            cover_letter = self.cover_agent.generate_letter(resume_profile, job_profile, ats_insights)
            
            trace_data["steps"].append({
                "step": "Cover_Letter_Synthesis",
                "status": "success",
                "result": cover_letter.model_dump()
            })

            # Step 9: Interview Prep Rubrics
            interview_prep = self.interview_agent.generate_prep(job_profile.job_title, gap_analysis)
            
            trace_data["steps"].append({
                "step": "Interview_Prep_Rubrics",
                "status": "success",
                "result": interview_prep.model_dump()
            })

            # Step 10: Restore Redacted Mappings client-side (De-redact final draft)
            restored_letter_draft = self.redactor.restore(
                cover_letter.cover_letter_draft, 
                resume_mappings
            )
            restored_letter_draft = self.redactor.restore(
                restored_letter_draft,
                job_mappings
            )
            cover_letter.cover_letter_draft = restored_letter_draft

            # Pipeline Success Output
            output = OrchestratorWorkflowOutput(
                session_id=session_id,
                status="success",
                redaction_mappings_count=mappings_count,
                security_scan=security_result,
                resume_analysis=resume_profile,
                job_analysis=job_profile,
                ats_scoring=ats_insights,
                market_intelligence=market_intel,
                career_gap=gap_analysis,
                career_roadmap=roadmap,
                cover_letter=cover_letter,
                interview_prep=interview_prep
            )
            
            self._save_telemetry(session_id, trace_data, output, traces_dir, reports_dir)
            return output

        except Exception as e:
            output = OrchestratorWorkflowOutput(
                session_id=session_id,
                status="error",
                error_message=str(e),
                redaction_mappings_count=0
            )
            trace_data["error"] = str(e)
            self._save_telemetry(session_id, trace_data, output, traces_dir, reports_dir)
            return output

    def _save_telemetry(
        self, 
        session_id: str, 
        trace: dict, 
        output: OrchestratorWorkflowOutput, 
        traces_dir: str, 
        reports_dir: str
    ):
        """Dumps traces and markdown reports to the artifacts directories automatically."""
        # 1. Save Trace JSON
        trace_path = os.path.join(traces_dir, f"trace_{session_id}.json")
        with open(trace_path, "w", encoding="utf-8") as f:
            json.dump(trace, f, indent=2)

        # 2. Save Markdown Report
        report_path = os.path.join(reports_dir, f"report_{session_id}.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"# Career Copilot Optimization Report\n\n")
            f.write(f"- **Session ID**: `{session_id}`\n")
            f.write(f"- **Status**: `{output.status}`\n")
            if output.error_message:
                f.write(f"- **Error**: {output.error_message}\n")
            f.write(f"- **Redaction Mappings**: {output.redaction_mappings_count}\n\n")
            
            if output.status == "success":
                f.write(f"## 📊 ATS Score: {output.ats_scoring.ats_score}%\n\n")
                f.write(f"### Matched Skills\n")
                f.write(", ".join([f"`{k}`" for k in output.ats_scoring.matched_keywords]) + "\n\n")
                f.write(f"### Missing Keywords\n")
                f.write(", ".join([f"`{k}`" for k in output.ats_scoring.missing_keywords]) + "\n\n")
                f.write(f"## 🎓 4-Week Career Sprint Roadmap\n\n")
                for item in output.career_roadmap.roadmap:
                    f.write(f"### Week {item.week}: {item.focus}\n")
                    for action in item.action_items:
                        f.write(f"- [ ] {action}\n")
                    f.write(f"\n")
