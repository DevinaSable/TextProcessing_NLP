from fastapi import FastAPI
from common.kafka_client import get_producer
import uuid

app = FastAPI()
producer = get_producer()

@app.post("/analyze")
async def analyze(payload: dict):
    event = {
        "event_id": str(uuid.uuid4()),
        "text": payload["text"]
    }

    producer.send("text.raw", event)
    producer.flush()

    return {"status": "queued", "event_id": event["event_id"]}