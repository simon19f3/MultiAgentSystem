from crewai import Task
from agents.executive_writer import executive_writer

summary_task = Task(
    description="""
    Write a 1–2 page executive summary for the startup:
    {business_idea}

    Use the market analysis, financial projections,
    risk assessment, and marketing strategy produced earlier.
    """,
    agent=executive_writer,
    expected_output="Executive summary"
)
