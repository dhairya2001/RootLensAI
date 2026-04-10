from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'logs-topic',
    bootstrap_servers='kafka:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

def consume_logs():
    logs = []
    for message in consumer:
        logs.append(message.value)
        if len(logs) >= 10:
            yield logs
            logs = []