from backend.agent.graph import agent
from backend.agent.state import AgentState


def process_agent_message(message: str):

    print("agent service is called");

    initial_state: AgentState = {
        "message": message,
        "job_requirement": None,
        "action": None,
        "messages": [],

        # Safety
        "tool_calls_count": 0,
        "executed_tools": [],
        "safety_error": None,

        # Token tracking
        "llm_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,

        # Budget
        "budget_error": None
    }

    result = agent.invoke(
        initial_state,
        config={"recursion_limit": 25}
    )

    return result