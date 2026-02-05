from crewai import Agent
from tools.search_tool import search_tool
from backend.llm_config import gemini_llm

risk_assessor = Agent(
    role="Risk Assessor",
    goal="Identify business risks and mitigation strategies for the startup idea provided.",
    backstory="Risk analysis specialist.",
    tools=[search_tool],
    llm=gemini_llm,
    verbose=True
)
