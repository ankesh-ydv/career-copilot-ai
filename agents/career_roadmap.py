from typing import List
from pydantic import BaseModel, Field
from google.adk import Agent
from .career_gap import CareerGapOutput

class WeeklyPlan(BaseModel):
    """
    Detailed actions and resources for a single week of the roadmap.
    """
    week: int = Field(description="The week number (1 to 4)")
    focus: str = Field(description="The focal skill or area of study for this week")
    action_items: List[str] = Field(description="Concrete verbs-based action items the student should perform")
    resources_or_projects: List[str] = Field(description="Suggested project scopes, online tutorials, or reference docs")

class CareerRoadmapOutput(BaseModel):
    """
    Pydantic schema representing the 4-week student improvement plan.
    """
    target_role: str = Field(description="The target job role the roadmap is tailored for")
    overall_strategy: str = Field(description="The overriding focus Strategy to bridge gaps efficiently")
    roadmap: List[WeeklyPlan] = Field(description="A sequential list of 4 weekly focus plans")

class CareerRoadmapAgent:
    """
    CareerRoadmapAgent creates a 4-week learning path to address candidate deficiencies.
    """
    def __init__(self, model_name: str = "gemini-2.5-flash"):
        system_instruction = (
            "You are an expert Career Mentor and Technical Instructor. Generate a detailed 4-week "
            "sprint roadmap to help a student bridge technical and soft skill gaps for a target role.\n"
            "Format the output strictly according to the specified Pydantic schema."
        )
        self.agent = Agent(
            name="career_roadmap_agent",
            model=model_name,
            instruction=system_instruction
        )

    def get_agent(self) -> Agent:
        """Returns the underlying Google ADK Agent instance."""
        return self.agent

    def generate_roadmap(
        self, 
        target_role: str, 
        gaps: CareerGapOutput
    ) -> CareerRoadmapOutput:
        """
        Executes weekly plan synthesis.
        
        Args:
            target_role (str): Target role title.
            gaps (CareerGapOutput): Identified skill/experience gaps.
            
        Returns:
            CareerRoadmapOutput: Weekly step-by-step career roadmap.
        """
        prompt = (
            f"Generate a 4-week roadmap for role: '{target_role}'.\n\n"
            f"Skill Gaps identified: {gaps.model_dump_json()}"
        )
        
        # TODO: Integrate Google ADK Agent run method here when active API keys are loaded.
        # Example pattern:
        # response = self.agent.run(prompt, response_schema=CareerRoadmapOutput)
        # return response

        # Local fallback execution for validation runs
        missing = [m.lower() for m in gaps.missing_skills]
        
        roadmap = []
        
        # Week 1 Focus
        w1_focus = "Docker basics & Containerization" if "docker" in missing else "Version control & Git structures"
        roadmap.append(
            WeeklyPlan(
                week=1,
                focus=w1_focus,
                action_items=[
                    "Install Docker Desktop locally and complete the getting started container build.",
                    "Write a Dockerfile to package a simple Python FastAPI application."
                ],
                resources_or_projects=["Docker Documentation: Get Started Tutorial"]
            )
        )
        
        # Week 2 Focus
        w2_focus = "SQL & Relational Databases" if "sql" in missing else "Advanced API development"
        roadmap.append(
            WeeklyPlan(
                week=2,
                focus=w2_focus,
                action_items=[
                    "Draft SQL schemas representing relational entities for a task manager application.",
                    "Execute basic CRUD operations (Insert, Update, Select, Join) in a SQLite DB."
                ],
                resources_or_projects=["SQLbolt Interactive Tutorials"]
            )
        )
        
        # Week 3 Focus
        roadmap.append(
            WeeklyPlan(
                week=3,
                focus="Integration of Skills (Python + SQL + Docker)",
                action_items=[
                    "Write a Python script that connects to a local database and queries data.",
                    "Build a docker-compose.yml file linking the Python backend service to a database service."
                ],
                resources_or_projects=["GitHub project: Multi-container Compose Reference"]
            )
        )
        
        # Week 4 Focus
        roadmap.append(
            WeeklyPlan(
                week=4,
                focus="Resume refinement and interview prep scenario training",
                action_items=[
                    "Integrate your containerized multi-service project achievements into your resume.",
                    "Simulate 3 behavioral mock interview scenarios describing database structure design."
                ],
                resources_or_projects=["Star Method prep sheets"]
            )
        )

        return CareerRoadmapOutput(
            target_role=target_role,
            overall_strategy="Prioritize foundational container packaging before layering on relational databases.",
            roadmap=roadmap
        )
