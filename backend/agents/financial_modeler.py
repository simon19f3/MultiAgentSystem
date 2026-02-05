from crewai import Agent
from tools.search_tool import search_tool
from backend.llm_config import gemini_llm

financial_modeler = Agent(
    role="Financial Modeler",
    goal="Create revenue projections and financial models for the startup idea based on market research.",
    backstory="Startup finance expert.",
    tools=[search_tool],
    llm=gemini_llm,
    verbose=True
)
