import os

from dotenv import load_dotenv


load_dotenv()

WABA_ID = os.getenv("WHATSAPP_BUSINESS_ACCOUNT_ID")
PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")


def process_message(payload: dict):

    print("whatsapp service is called");

    from backend.services.agent_service import process_agent_message
    for entry in payload.get("entry", []):

        if entry.get("id") != WABA_ID:
            continue

        for change in entry.get("changes", []):

            if change.get("field") != "messages":
                continue

            value = change.get("value", {})

            metadata = value.get("metadata", {})

            if metadata.get("phone_number_id") != PHONE_NUMBER_ID:
                continue

            for message in value.get("messages", []):

                if message.get("type") != "text":
                    continue

                text = message.get("text", {}).get("body", "")

                if not text.strip():
                    continue

                try:

                    result = process_agent_message(text)

                    print("\n--- AI Agent Result ---", flush=True)

                    print("Action:", result["action"], flush=True)
                    print("LLM Calls:", result["llm_calls"], flush=True)
                    print("Tool Calls:", result["tool_calls_count"], flush=True)
                    print("Executed Tools:", result["executed_tools"], flush=True)
                    print("Input Tokens:", result["input_tokens"], flush=True)
                    print("Output Tokens:", result["output_tokens"], flush=True)
                    print("Total Tokens:", result["total_tokens"], flush=True)
                    print("Safety Error:", result["safety_error"], flush=True)
                    print("Budget Error:", result["budget_error"], flush=True)

                except Exception as error:

                    print(
                        "Agent execution failed:",
                        type(error).__name__,
                        flush=True
                    )