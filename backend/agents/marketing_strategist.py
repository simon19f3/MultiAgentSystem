from crewai import Agent
from tools.search_tool import search_tool
from backend.llm_config import gemini_llm

marketing_strategist = Agent(
    role="Marketing Strategist",
    goal="Build a go-to-market strategy for the startup idea provided.",
    backstory="Growth-focused marketing expert.",
    tools=[search_tool],
    llm=gemini_llm,
    verbose=True
)
