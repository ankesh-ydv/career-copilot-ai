from google.adk import Workflow
from .security_guard import SecurityGuardAgent
from .resume_analysis import ResumeAnalysisAgent
from .job_analysis import JobAnalysisAgent
from .ats_scoring import ATSScoringAgent
from .market_intelligence import MarketIntelligenceAgent
from .career_gap import CareerGapAgent
from .career_roadmap import CareerRoadmapAgent
from .cover_letter import CoverLetterAgent
from .interview_prep import InterviewPrepAgent

def create_career_copilot_workflow() -> Workflow:
    """
    Creates and returns the final Google ADK Workflow orchestrating the multi-agent system.
    
    Dataflow graph:
    START -> SecurityGuardAgent -> ResumeAnalysisAgent -> JobAnalysisAgent -> ATSScoringAgent
          -> MarketIntelligenceAgent -> CareerGapAgent -> CareerRoadmapAgent -> CoverLetterAgent
          -> InterviewPrepAgent -> END
    """
    # 1. Instantiate all agents
    sec_agent = SecurityGuardAgent().get_agent()
    resume_agent = ResumeAnalysisAgent().get_agent()
    job_agent = JobAnalysisAgent().get_agent()
    ats_agent = ATSScoringAgent().get_agent()
    market_agent = MarketIntelligenceAgent().get_agent()
    gap_agent = CareerGapAgent().get_agent()
    roadmap_agent = CareerRoadmapAgent().get_agent()
    cover_agent = CoverLetterAgent().get_agent()
    interview_agent = InterviewPrepAgent().get_agent()

    # 2. Build Sequential & Conditional ADK Workflow Graph
    workflow = Workflow(
        name="career_copilot_workflow",
        edges=[
            ("START", sec_agent),
            (sec_agent, resume_agent),
            (resume_agent, job_agent),
            (job_agent, ats_agent),
            (ats_agent, market_agent),
            (market_agent, gap_agent),
            (gap_agent, roadmap_agent),
            (roadmap_agent, cover_agent),
            (cover_agent, interview_agent),
        ]
    )

    return workflow
