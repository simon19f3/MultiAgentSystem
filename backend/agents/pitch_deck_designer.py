from crewai import Agent
from backend.llm_config import gemini_llm

pitch_deck_designer = Agent(
    role="Pitch Deck Designer",
    goal="Create a structured startup pitch deck for the business idea provided.",
    backstory="Startup pitch presentation expert.",
    llm=gemini_llm,
    verbose=True
)
