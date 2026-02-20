from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from fastapi.staticfiles import StaticFiles
from twilio.rest import Client
import os

app = FastAPI()

# Serve frontend
app.mount("/", StaticFiles(directory="static", html=True), name="static")

client = Client(
    os.environ["TWILIO_ACCOUNT_SID"],
    os.environ["TWILIO_AUTH_TOKEN"]
)

TWILIO_NUMBER = os.environ["TWILIO_PHONE_NUMBER"]
PUBLIC_BASE_URL = os.environ["PUBLIC_BASE_URL"]

@app.post("/call")
def make_call(to_number: str):
    call = client.calls.create(
        to=to_number,
        from_=TWILIO_NUMBER,
        url=f"{PUBLIC_BASE_URL}/voice"
    )
    return {"status": "calling", "sid": call.sid}

@app.post("/voice")
def voice():
    return PlainTextResponse(
        "<Response><Dial/></Response>",
        media_type="application/xml"
    )
