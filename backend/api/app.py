import os
import hmac
import hashlib
import traceback

from dotenv import load_dotenv
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import PlainTextResponse
from starlette.concurrency import run_in_threadpool

from backend.services.whatsapp_service import process_message

load_dotenv()

app = FastAPI()


@app.get("/")
def health_check():
    return {"status": "running"}


@app.get("/webhook")
def verify_webhook(request: Request):

    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if (
        mode == "subscribe"
        and token == os.getenv("WHATSAPP_VERIFY_TOKEN")
        and challenge is not None
    ):
        return PlainTextResponse(challenge)

    raise HTTPException(
        status_code=403,
        detail="Verification failed"
    )


@app.post("/webhook")
async def receive_message(request: Request):

    try:

        print("STEP 1: Webhook received", flush=True)

        body = await request.body()

        app_secret = os.environ["WHATSAPP_APP_SECRET"]

        expected_signature = "sha256=" + hmac.new(
            app_secret.encode(),
            body,
            hashlib.sha256
        ).hexdigest()

        signature = request.headers.get(
            "X-Hub-Signature-256", ""
        )

        if not hmac.compare_digest(
            signature, expected_signature
        ):
            raise HTTPException(
                status_code=403,
                detail="Invalid signature"
            )

        print("STEP 2: Signature verified", flush=True)

        payload = await request.json()

        print("STEP 3: Payload parsed", flush=True)

        print("STEP 4: Starting message processing", flush=True)

        await run_in_threadpool(process_message, payload)

        print("STEP 5: Message processing returned", flush=True)

        return {"status": "received"}

    except HTTPException:
        raise

    except Exception as error:

        print(
            "WEBHOOK ERROR:", type(error).__name__,
            flush=True
        )

        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )