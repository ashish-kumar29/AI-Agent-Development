from crewai import Crew, Process

from agents import (
    researcher,
    coder,
    reviewer
)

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
    process=Process.sequential,
    verbose=True
)
