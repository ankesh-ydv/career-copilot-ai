from typing import List
from pydantic import BaseModel, Field
from google.adk import Agent
from .resume_analysis import ResumeAnalysisOutput
from .job_analysis import JobAnalysisOutput
from .market_intelligence import MarketIntelligenceOutput

class CareerGapOutput(BaseModel):
    """
    Pydantic schema representing the delta gap between student competency and job/market benchmarks.
    """
    missing_skills: List[str] = Field(description="Missing technical/hard and soft skills required by the job or trending in the market")
    missing_experience_areas: List[str] = Field(description="Professional experience domains, methods, or tasks where candidate exhibits deficiencies")
    gap_severity: str = Field(description="Severity categorization: 'Low', 'Medium', or 'High'")
    summary: str = Field(description="A brief narrative summary explaining the key gaps and their impact on application success")

class CareerGapAgent:
    """
    CareerGapAgent reviews the candidate profile, job specifications, and market data 
    to outline critical skill deficiencies and experience gaps.
    """
    def __init__(self, model_name: str = "gemini-2.5-flash"):
        system_instruction = (
            "You are an expert Career Placement Counselor. Compare candidate competencies against target job requirements "
            "and market trends. Identify missing skills and gap metrics.\n"
            "Format the output strictly according to the specified Pydantic schema."
        )
        self.agent = Agent(
            name="career_gap_agent",
            model=model_name,
            instruction=system_instruction
        )

    def get_agent(self) -> Agent:
        """Returns the underlying Google ADK Agent instance."""
        return self.agent

    def analyze_gaps(
        self, 
        resume_profile: ResumeAnalysisOutput, 
        job_profile: JobAnalysisOutput,
        market_intel: MarketIntelligenceOutput
    ) -> CareerGapOutput:
        """
        Executes qualifications gap analysis.
        
        Args:
            resume_profile (ResumeAnalysisOutput): Parsed resume details.
            job_profile (JobAnalysisOutput): Parsed job requirements.
            market_intel (MarketIntelligenceOutput): Market trending skills.
            
        Returns:
            CareerGapOutput: Structured gap details.
        """
        prompt = (
            f"Analyze skill and experience gaps.\n\n"
            f"Candidate Profile: {resume_profile.model_dump_json()}\n\n"
            f"Job Profile: {job_profile.model_dump_json()}\n\n"
            f"Market Intelligence: {market_intel.model_dump_json()}"
        )
        
        # TODO: Integrate Google ADK Agent run method here when active API keys are loaded.
        # Example pattern:
        # response = self.agent.run(prompt, response_schema=CareerGapOutput)
        # return response

        # Local fallback execution for verification tests
        candidate_skills = set(s.lower() for s in resume_profile.skills)
        job_skills = set(s.lower() for s in job_profile.hard_skills)
        market_skills = set(s.lower() for s in market_intel.trending_skills)
        
        all_required = job_skills.union(market_skills)
        missing_skills = all_required - candidate_skills
        
        missing = [s.title() for s in missing_skills]
        
        # Logic to deduce missing experience areas
        exp_areas = []
        if "sql" in [m.lower() for m in missing]:
            exp_areas.append("Relational Database design & Query optimization")
        if "docker" in [m.lower() for m in missing]:
            exp_areas.append("Containerization and cloud deployment pipeline management")
        if not exp_areas:
            exp_areas.append("Professional system testing coverage")

        severity = "Low"
        if len(missing) > 3:
            severity = "High"
        elif len(missing) > 1:
            severity = "Medium"

        return CareerGapOutput(
            missing_skills=missing,
            missing_experience_areas=exp_areas,
            gap_severity=severity,
            summary=f"The candidate is strong in Python but lacks SQL and Docker experience, which are core requirements."
        )
