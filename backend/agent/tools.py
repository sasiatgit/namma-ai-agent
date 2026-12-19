from langchain_core.tools import tool


@tool
def check_existing_project(role: str) -> dict:
    """Check whether a similar project already exists."""

    print("Executing check_existing_project")

    return {
        "role": role,
        "exists": False
    }


@tool
def prepare_project_draft(
    role: str,
    budget: float | None = None
) -> dict:
    """Prepare a simulated project draft for human review."""

    print("Executing prepare_project_draft")

    return {
        "project_id": "DRAFT-001",
        "role": role,
        "budget": budget,
        "status": "PENDING_APPROVAL"
    }


tools = [
    check_existing_project,
    prepare_project_draft
]