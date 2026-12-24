from crewai import Task

from agents import (
    researcher,
    coder,
    reviewer
)

researcher_task = Task(
    description=(
        "Research the concept of "
        "autonomous AI agents. "
        "Explain the agent loop,"
        "tools, state and observations."
        "Before completing the task, use"
        "the MCP Current Time tool and "
        "include the returned time"
    ),
    expected_output=(
        "A concise technical explanation"
        "of autonomous AI agents"
        "including the current time "
        "obtained from the MCP tool"
    ),
    agent=researcher
)

coding_task = Task(
    description=(
        "Using the research provided by"
        "the researcher, create a simple"
        "Python example of an AI agent loop"
    ),
    expected_output=(
        "A complete small python code example"
        "wit a short explanation"
    ),
    agent=coder,
    context=[researcher_task]
)

reviewer_task = Task(
    description=(
        "Review the python code produced"
        "by the developer. Identify"
        "errors and suggest improvements only if it is very big issue."
    ),
    expected_output=(
        "A code review containing"
        "identified problems and "
        "recommanded improvements"
    ),
    agent=reviewer,
    context=[coding_task]
)
