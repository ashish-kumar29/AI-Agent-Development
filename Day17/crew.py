from crewai import Crew, Process

from agents import (
    researcher,
    coder,
    reviewer
)

from llm import manager_llm

from tasks import (
    researcher_task,
    coding_task,
    reviewer_task
)

crew = Crew(
    agents=[
        researcher, coder, reviewer
    ],
    tasks=[
        researcher_task, coding_task, reviewer_task
    ],
    process=Process.hierarchical,
    manager_llm=manager_llm,
    verbose=True
)
