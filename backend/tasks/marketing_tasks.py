from crewai import Task
from agents.marketing_strategist import marketing_strategist

marketing_task = Task(
    description="""
    Develop a go-to-market strategy, pricing model,
    customer acquisition channels, and marketing budget
    for the startup idea: {business_idea}

    Target market: {target_market}
    Budget: {budget}
    """,
    agent=marketing_strategist,
    expected_output="Marketing strategy roadmap"
)
