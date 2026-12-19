from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition

from backend.agent.state import AgentState

from backend.agent.nodes import (
    classification_node,
    route_message,
    review_node,
    ignore_node,
    agent_node,
    safety_node,
    route_safety,
    blocked_node,
    safe_tool_node,
    budget_node,
    route_budget,
    budget_exhausted_node
)

workflow = StateGraph(AgentState)

# Register nodes
workflow.add_node("classify", classification_node)
workflow.add_node("review", review_node)
workflow.add_node("ignore", ignore_node)
workflow.add_node("agent", agent_node)
workflow.add_node("safety", safety_node)
workflow.add_node("blocked", blocked_node)
workflow.add_node("tools", safe_tool_node)

# Budget nodes
workflow.add_node("budget", budget_node)
workflow.add_node("exhausted", budget_exhausted_node)

workflow.add_edge(START, "classify")

workflow.add_conditional_edges(
    "classify",
    route_message,
    {
        "review": "review",
        "ignore": "ignore",
        "failed": END
    }
)

workflow.add_edge("ignore", END)

# Check budget before invoking the agent
workflow.add_edge("review", "budget")

workflow.add_conditional_edges(
    "budget",
    route_budget,
    {
        "agent": "agent",
        "exhausted": "exhausted"
    }
)

workflow.add_edge("exhausted", END)

# Tool routing
workflow.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "safety",
        "__end__": END
    }
)

workflow.add_conditional_edges(
    "safety",
    route_safety,
    {
        "tools": "tools",
        "blocked": "blocked"
    }
)

workflow.add_edge("blocked", END)

# Check budget before the next LLM invocation
workflow.add_edge("tools", "budget")

agent = workflow.compile()