from typing import List
from pydantic import BaseModel, Field
from google.adk import Agent
from .resume_analysis import ResumeAnalysisOutput
from .job_analysis import JobAnalysisOutput
from .ats_scoring import ATSScoringOutput

class CoverLetterOutput(BaseModel):
    """
    Pydantic schema representing the generated cover letter draft.
    """
    cover_letter_draft: str = Field(description="The complete, tailored cover letter text body")
    key_highlights_addressed: List[str] = Field(description="Key skills/projects addressed in the cover letter")

class CoverLetterAgent:
    """
    CoverLetterAgent generates professional, tailored cover letters mapping candidate achievements
    directly to target job specifications.
    """
    def __init__(self, model_name: str = "gemini-2.5-flash"):
        system_instruction = (
            "You are an expert Career Placement Consultant and copywriter. Draft a persuasive, "
            "professional cover letter matching candidate qualifications to the job description.\n"
            "Format the output strictly according to the specified Pydantic schema."
        )
        self.agent = Agent(
            name="cover_letter_agent",
            model=model_name,
            instruction=system_instruction
        )

    def get_agent(self) -> Agent:
        """Returns the underlying Google ADK Agent instance."""
        return self.agent

    def generate_letter(
        self, 
        resume_profile: ResumeAnalysisOutput, 
        job_profile: JobAnalysisOutput,
        ats_insights: ATSScoringOutput
    ) -> CoverLetterOutput:
        """
        Drafts a tailored cover letter.
        
        Args:
            resume_profile (ResumeAnalysisOutput): Parsed resume profile.
            job_profile (JobAnalysisOutput): Target job profile.
            ats_insights (ATSScoringOutput): Score and recommendation metrics.
            
        Returns:
            CoverLetterOutput: Structured letter output.
        """
        prompt = (
            f"Draft cover letter.\n\n"
            f"Candidate profile: {resume_profile.model_dump_json()}\n\n"
            f"Job requirements: {job_profile.model_dump_json()}\n\n"
            f"ATS insights: {ats_insights.model_dump_json()}"
        )
        
        # TODO: Integrate Google ADK Agent run method here when active API keys are loaded.
        # Example pattern:
        # response = self.agent.run(prompt, response_schema=CoverLetterOutput)
        # return response

        # Local fallback simulation
        draft = (
            "Dear Hiring Manager,\n\n"
            f"I am writing to express my enthusiastic interest in the {job_profile.job_title} role at your company. "
            f"With a strong foundation in Computer Science and hands-on experience in "
            f"{', '.join(resume_profile.skills[:3])}, I am confident in my ability to contribute "
            "to your engineering objectives.\n\n"
            "My experience containerizing microservices perfectly matches your requirements. "
            "I look forward to discussing how my skills align with your targets.\n\n"
            "Sincerely,\n[REDACTED_NAME]"
        )

        return CoverLetterOutput(
            cover_letter_draft=draft,
            key_highlights_addressed=["Python", "Docker", "REST APIs"]
        )
