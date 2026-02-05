from crewai import Task
from agents.market_analyst import market_analyst

market_task = Task(
    description="""
    Research the industry, competitors, trends, and market size
    for the startup idea: {business_idea}

    Target market: {target_market}
    Available budget: {budget}
    """,
    agent=market_analyst,
    expected_output="Detailed market analysis report"
)
