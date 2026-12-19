import os


def process_message(payload: dict):

    for entry in payload.get("entry", []):

        if entry.get("id") != os.getenv(
            "WHATSAPP_BUSINESS_ACCOUNT_ID"
        ):
            continue

        for change in entry.get("changes", []):

            value = change.get("value", {})

            phone_id = value.get(
                "metadata", {}
            ).get("phone_number_id")

            if phone_id != os.getenv(
                "WHATSAPP_PHONE_NUMBER_ID"
            ):
                continue

            for message in value.get("messages", []):

                if message.get("type") == "text":

                    sender = message.get("from")
                    text = message["text"]["body"]

                    print(f"Sender: {sender}")
                    print(f"Message: {text}")