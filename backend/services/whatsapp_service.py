import os

from dotenv import load_dotenv


load_dotenv()

WABA_ID = os.getenv("WHATSAPP_BUSINESS_ACCOUNT_ID")
PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")


def process_message(payload: dict):

    print("WhatsApp service is called", flush=True)

    from backend.services.agent_service import process_agent_message

    print("WABA configured:", bool(WABA_ID), flush=True)
    print("Phone ID configured:", bool(PHONE_NUMBER_ID), flush=True)

    for entry in payload.get("entry", []):

        if entry.get("id") != WABA_ID:
            print("SKIPPED: WABA ID mismatch", flush=True)
            continue

        print("WABA ID matched", flush=True)

        for change in entry.get("changes", []):

            if change.get("field") != "messages":
                print("SKIPPED: Invalid field", flush=True)
                continue

            value = change.get("value", {})
            metadata = value.get("metadata", {})

            if metadata.get("phone_number_id") != PHONE_NUMBER_ID:
                print("SKIPPED: Phone ID mismatch", flush=True)
                continue

            print("Phone ID matched", flush=True)

            print(
                "Message count:",
                len(value.get("messages", [])),
                flush=True
            )

            for message in value.get("messages", []):

                if message.get("type") != "text":
                    print("SKIPPED: Non-text message", flush=True)
                    continue

                text = message.get("text", {}).get("body", "")

                if not text.strip():
                    print("SKIPPED: Empty text", flush=True)
                    continue

                print("Invoking AI agent", flush=True)