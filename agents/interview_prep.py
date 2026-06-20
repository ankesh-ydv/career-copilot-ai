from typing import List
from pydantic import BaseModel, Field
from google.adk import Agent
from .career_gap import CareerGapOutput

class InterviewQuestion(BaseModel):
    """
    Structured mock interview question with recruiter intent and grading guidelines.
    """
    id: int = Field(description="Sequential identifier")
    type: str = Field(description="Type of question: 'Technical' or 'Behavioral'")
    question: str = Field(description="The mock interview question text")
    intent: str = Field(description="The underlying intent of the interviewer")
    key_evaluation_rubric: List[str] = Field(description="Crucial answers/keywords recruiters look for")
    sample_answer_tip: str = Field(description="A tip or strategy guideline to answer this question")

class InterviewPrepOutput(BaseModel):
    """
    Pydantic schema representing the full prep question set.
    """
    questions: List[InterviewQuestion] = Field(description="List of mock interview questions")

class InterviewPrepAgent:
    """
    InterviewPrepAgent constructs mock interview prep questions and answer rubrics using Gemini.
    """
    def __init__(self, model_name: str = "gemini-2.5-flash"):
        system_instruction = (
            "You are a Technical Recruiter and Hiring Coordinator. Generate mock interview questions "
            "focusing specifically on the identified technical deficiencies and general behavioral markers.\n"
            "Format the output strictly according to the specified Pydantic schema."
        )
        self.agent = Agent(
            name="interview_prep_agent",
            model=model_name,
            instruction=system_instruction
        )

    def get_agent(self) -> Agent:
        """Returns the underlying Google ADK Agent instance."""
        return self.agent

    def generate_prep(
        self, 
        target_job: str, 
        gaps: CareerGapOutput
    ) -> InterviewPrepOutput:
        """
        Generates custom interview questions.
        
        Args:
            target_job (str): Target job title.
            gaps (CareerGapOutput): Skill gaps.
            
        Returns:
            InterviewPrepOutput: Structured interview questions list.
        """
        prompt = (
            f"Generate mock interview prep questions for role: '{target_job}'.\n\n"
            f"Candidate gaps: {gaps.model_dump_json()}"
        )
        
        # TODO: Integrate Google ADK Agent run method here when active API keys are loaded.
        # Example pattern:
        # response = self.agent.run(prompt, response_schema=InterviewPrepOutput)
        # return response

        # Local fallback execution
        questions = [
            InterviewQuestion(
                id=1,
                type="Technical",
                question="How do you handle relational schema migrations when updating a backend service database?",
                intent="To evaluate database management competency and understanding of SQL schemas.",
                key_evaluation_rubric=["Altering tables", "Database migrations tools", "Rollback actions"],
                sample_answer_tip="Highlight experience with migrations tools or sqlite schema definition syntax."
            ),
            InterviewQuestion(
                id=2,
                type="Behavioral",
                question="Tell me about a time you had to adapt to a development tool or package you had never used before.",
                intent="To assess learning agility and adaptiveness.",
                key_evaluation_rubric=["Agile mindset", "Reference manuals study", "Proactive troubleshooting"],
                sample_answer_tip="Use the STAR method: describe a project task, the hurdle, your solution, and result."
            )
        ]

        return InterviewPrepOutput(questions=questions)
