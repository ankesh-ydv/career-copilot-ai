from typing import List
from pydantic import BaseModel, Field
from google.adk import Agent
from .resume_analysis import ResumeAnalysisOutput
from .job_analysis import JobAnalysisOutput

class ATSScoringOutput(BaseModel):
    """
    Pydantic schema representing the calculated ATS match statistics and recommendations.
    """
    ats_score: int = Field(
        description="Overall ATS compatibility grade (0-100) based on keyword matching, skills overlap, and experience alignment"
    )
    matched_keywords: List[str] = Field(
        description="Keywords found in the candidate resume that align with job description requirements"
    )
    missing_keywords: List[str] = Field(
        description="Critical keywords or requirements mentioned in the job description that are missing from the resume"
    )
    recommendations: List[str] = Field(
        description="Actionable advice on how to improve the resume matching score (e.g. skills addition, formatting changes)"
    )

class ATSScoringAgent:
    """
    ATSScoringAgent computes compatibility overlap between job descriptions and student qualifications.
    """
    def __init__(self, model_name: str = "gemini-2.5-flash"):
        system_instruction = (
            "You are an ATS Algorithms expert. Compare the parsed Candidate Profile and the Job Profile.\n\n"
            "Assess technical capabilities alignment, calculate the keyword overlap ratio, "
            "and compute a composite matching score (0 to 100).\n"
            "Format the output strictly according to the specified Pydantic schema."
        )
        self.agent = Agent(
            name="ats_scoring_agent",
            model=model_name,
            instruction=system_instruction
        )

    def get_agent(self) -> Agent:
        """Returns the underlying Google ADK Agent instance."""
        return self.agent

    def score(
        self, 
        resume_profile: ResumeAnalysisOutput, 
        job_profile: JobAnalysisOutput
    ) -> ATSScoringOutput:
        """
        Executes ATS compatibility evaluation.
        
        Args:
            resume_profile (ResumeAnalysisOutput): Parsed candidate resume details.
            job_profile (JobAnalysisOutput): Parsed job requirements details.
            
        Returns:
            ATSScoringOutput: Structured grading metrics.
        """
        prompt = (
            f"Analyze the compatibility score.\n\n"
            f"Candidate Profile: {resume_profile.model_dump_json()}\n\n"
            f"Job Profile: {job_profile.model_dump_json()}"
        )
        
        # TODO: Integrate Google ADK Agent run method here when active API keys are loaded.
        # Example pattern:
        # response = self.agent.run(prompt, response_schema=ATSScoringOutput)
        # return response

        # Local fallback execution for verification tests
        candidate_skills = set(s.lower() for s in resume_profile.skills)
        job_skills = set(s.lower() for s in job_profile.hard_skills)
        
        matched_skills = candidate_skills.intersection(job_skills)
        missing_skills = job_skills - candidate_skills

        matched = [s.title() for s in matched_skills]
        missing = [s.title() for s in missing_skills]

        # Calculate a mock score based on overlap percentage
        total_reqs = len(job_skills)
        if total_reqs > 0:
            match_ratio = len(matched_skills) / total_reqs
            ats_score = int(30 + match_ratio * 70)  # Baseline is 30, scales to 100
        else:
            ats_score = 75

        recommendations = []
        for miss in missing:
            recommendations.append(f"Add projects or experience demonstrating proficiency in {miss}.")

        return ATSScoringOutput(
            ats_score=ats_score,
            matched_keywords=matched,
            missing_keywords=missing,
            recommendations=recommendations
        )
