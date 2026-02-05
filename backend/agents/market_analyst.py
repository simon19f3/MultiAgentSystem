from crewai import Agent
from tools.search_tool import search_tool
from backend.llm_config import gemini_llm

market_analyst = Agent(
    role="Market Analyst",
    goal="Analyze market size, competitors, and trends for the startup idea provided.",
    backstory="Expert in startup market research and competitive analysis.",
    tools=[search_tool],
    llm=gemini_llm,     # ✅ CRITICAL
    verbose=True
)
