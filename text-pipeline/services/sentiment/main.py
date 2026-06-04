from common.kafka_client import get_consumer, get_producer
from textblob import TextBlob
import traceback

consumer = get_consumer("text.raw", "sentiment-group")
producer = get_producer()

for message in consumer:
    event = message.value

    try:
        text = event["text"]
        sentiment = TextBlob(text).sentiment.polarity

        result = {
            "event_id": event["event_id"],
            "sentiment": sentiment
        }

        producer.send("text.sentiment", result)

    except Exception as e:
        producer.send("text.failed", {
            "event": event,
            "error": str(e)
        })