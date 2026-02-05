from crewai import Task
from agents.financial_modeler import financial_modeler

finance_task = Task(
    description="""
    Create revenue projections, expense breakdown,
    break-even analysis, and a 3-year financial forecast
    for the startup idea: {business_idea}

    Target market: {target_market}
    Budget constraint: {budget}
    """,
    agent=financial_modeler,
    expected_output="Financial projections and models"
)
