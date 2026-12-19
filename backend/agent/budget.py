from backend.agent.state import AgentState


MAX_LLM_CALLS = 5
MAX_TOTAL_TOKENS = 5000


def track_usage(state: AgentState, response):

    usage = response.usage_metadata or {}

    input_tokens = usage.get("input_tokens", 0)
    output_tokens = usage.get("output_tokens", 0)
    total_tokens = usage.get(
        "total_tokens",
        input_tokens + output_tokens
    )

    return {
        "llm_calls": state["llm_calls"] + 1,
        "input_tokens": state["input_tokens"] + input_tokens,
        "output_tokens": state["output_tokens"] + output_tokens,
        "total_tokens": state["total_tokens"] + total_tokens
    }


def validate_budget(state: AgentState):

    if state["llm_calls"] >= MAX_LLM_CALLS:
        return "Maximum LLM invocations reached"

    if state["total_tokens"] >= MAX_TOTAL_TOKENS:
        return "Maximum token budget reached"

    return None