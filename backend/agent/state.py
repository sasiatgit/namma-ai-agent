from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

from backend.models.message_schema import JobRequirement


class AgentState(TypedDict):

    message: str
    job_requirement: JobRequirement | None
    action: str | None

    messages: Annotated[
        list[BaseMessage],
        add_messages
    ]

    # Safety
    tool_calls_count: int
    executed_tools: list[str]
    safety_error: str | None

    # Token tracking
    llm_calls: int
    input_tokens: int
    output_tokens: int
    total_tokens: int

    # Budget control
    budget_error: str | None