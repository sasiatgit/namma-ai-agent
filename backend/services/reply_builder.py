def build_reply(result: dict) -> str | None:

    if result["action"] != "REVIEW_REQUIRED":
        return None

    requirement = result["job_requirement"]

    return (
        "Thank you for sharing your project requirement.\n\n"
        f"Role: {requirement.role or 'Not specified'}\n"
        f"Experience: {requirement.experience_years if requirement.experience_years is not None else 'Not specified'}\n"
        f"Budget: {requirement.budget if requirement.budget is not None else 'Not specified'} "
        f"{requirement.currency or ''}\n"
        f"Work Mode: {requirement.work_mode or 'Not specified'}\n\n"
        "Your requirement has been processed for review.\n"
        "No project has been published yet."
    )