from backend.services.agent_service import process_agent_message


while True:

    message = input("\nWhatsApp Message: ")

    if message == "exit":
        break

    result = process_agent_message(message)

    requirement = result["job_requirement"]

    if requirement is not None:
        print(requirement.model_dump_json(indent=4))

    print("Action:", result["action"])
    print("LLM Calls:", result["llm_calls"])
    print("Tool Calls:", result["tool_calls_count"])
    print("Total Tokens:", result["total_tokens"])