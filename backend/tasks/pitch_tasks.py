from crewai import Task
from agents.pitch_deck_designer import pitch_deck_designer

pitch_task = Task(
    description="""
    Create a pitch deck slide outline for the startup:
    {business_idea}

    Include:
    - Problem
    - Solution
    - Market size
    - Business model
    - Financials (with chart descriptions)
    - Risks
    - Go-to-market strategy
    - Funding ask

    Target market: {target_market}
    Budget context: {budget}
    """,
    agent=pitch_deck_designer,
    expected_output="Pitch deck outline"
)
