from crewai import Task
from agents.risk_assessor import risk_assessor

risk_task = Task(
    description="""
    Identify market, operational, and financial risks
    for the startup idea: {business_idea}

    Target market: {target_market}
    Provide a risk matrix with mitigation strategies.
    """,
    agent=risk_assessor,
    expected_output="Risk matrix"
)
