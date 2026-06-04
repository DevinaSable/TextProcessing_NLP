from common.kafka_client import get_consumer, get_producer
import spacy
import traceback

# Load model once (important for performance)
nlp = spacy.load("en_core_web_sm")

consumer = get_consumer("text.raw", "entity-group")
producer = get_producer()

for message in consumer:
    event = message.value

    try:
        text = event["text"]

        doc = nlp(text)

        entities = [
            {"text": ent.text, "label": ent.label_}
            for ent in doc.ents
        ]

        result = {
            "event_id": event["event_id"],
            "entities": entities
        }

        producer.send("text.entities", result)

    except Exception as e:
        producer.send("text.failed", {
            "event": event,
            "error": str(e),
            "trace": traceback.format_exc()
        })