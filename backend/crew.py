from crewai import Crew, Process
from backend.llm_config import gemini_llm

from tasks.market_tasks import market_task
from tasks.finance_tasks import finance_task
from tasks.risk_tasks import risk_task
from tasks.marketing_tasks import marketing_task
from tasks.summary_tasks import summary_task
from tasks.pitch_tasks import pitch_task

crew = Crew(
    agents=[
        market_task.agent,
        finance_task.agent,
        risk_task.agent,
        marketing_task.agent,
        summary_task.agent,
        pitch_task.agent,
    ],
    tasks=[
        market_task,
        finance_task,
        risk_task,
        marketing_task,
        summary_task,
        pitch_task,
    ],
    process=Process.hierarchical,
    manager_llm=gemini_llm,   # ✅ REQUIRED FIX
    verbose=True
)
