import os
import httpx

from dotenv import load_dotenv

load_dotenv()


def send_whatsapp_reply(to: str, message: str):

    access_token = os.environ["WHATSAPP_ACCESS_TOKEN"]
    phone_number_id = os.environ["WHATSAPP_PHONE_NUMBER_ID"]
    api_version = os.environ["WHATSAPP_API_VERSION"]

    url = (
        f"https://graph.facebook.com/"
        f"{api_version}/{phone_number_id}/messages"
    )

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {
            "body": message
        }
    }

    response = httpx.post(
        url,
        headers=headers,
        json=payload,
        timeout=30
    )

    if response.is_error:
        error = response.json().get("error", {})

        print("Meta HTTP Status:", response.status_code, flush=True)
        print("Meta Error Code:", error.get("code"), flush=True)
        print("Meta Error Subcode:", error.get("error_subcode"), flush=True)
        print("Meta Error Message:", error.get("message"), flush=True)

    response.raise_for_status()

    return response.json()