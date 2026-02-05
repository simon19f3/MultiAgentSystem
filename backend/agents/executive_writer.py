from crewai import Agent
from backend.llm_config import gemini_llm

executive_writer = Agent(
    role="Executive Summary Writer",
    goal="Write a persuasive executive summary for the startup based on the provided information.",
    backstory="VC-style business writer.",
    llm=gemini_llm,
    verbose=True
)
