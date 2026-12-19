import json

from langchain_core.messages import ToolMessage
from backend.agent.state import AgentState


ALLOWED_TOOLS = {
    "check_existing_project",
    "prepare_project_draft"
}

MAX_TOOL_CALLS = 2


def validate_tool_call(state: AgentState):

    tool_calls = state["messages"][-1].tool_calls
    requirement = state["job_requirement"]

    # Guardrail 1: Execution limit
    if state["tool_calls_count"] + len(tool_calls) > MAX_TOOL_CALLS:
        return "Maximum tool calls exceeded"

    # Allow only one tool per iteration
    if len(tool_calls) != 1:
        return "Only one tool call per iteration is allowed"

    call = tool_calls[0]
    name = call["name"]
    args = call["args"]

    # Guardrail 2: Tool authorization
    if name not in ALLOWED_TOOLS:
        return "Unauthorized tool"

    if name in state["executed_tools"]:
        return "Repeated tool execution"

    # Guardrail 3: Argument validation
    if requirement is None or not requirement.is_job_requirement:
        return "Invalid job requirement"

    if not requirement.role:
        return "Required role is missing"

    if args.get("role") != requirement.role:
        return "Role does not match extracted data"

    if name == "prepare_project_draft":

        if args.get("budget") != requirement.budget:
            return "Budget does not match extracted data"

        # Guardrail 4: Execution order
        if "check_existing_project" not in state["executed_tools"]:
            return "Duplicate check must be executed first"

        last_result = state["messages"][-2]

        if not isinstance(last_result, ToolMessage):
            return "Duplicate check result is missing"

        try:
            result = json.loads(last_result.content)
        except (ValueError, TypeError):
            return "Invalid duplicate check result"

        if not isinstance(result, dict) or result.get("exists") is not False:
            return "Duplicate project or insufficient evidence"

    return None