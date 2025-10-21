from confluent_kafka import KafkaError
import time
import json
from src.kafka.client import KafkaClient

class KafkaHandler:
    def __init__(self, client: KafkaClient, topic: str):
        self.client = client
        self.topic = topic

    def publish(self, key: str, value: dict):
        producer = self.client.create_producer()
        # Serialize dict to JSON string
        producer.produce(self.topic, key=key, value=json.dumps(value))
        producer.flush()

    def consume(self, timeout: float = 5):
        consumer = self.client.create_consumer(self.topic)
        start_time = time.time()
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                if time.time() - start_time > timeout:
                    consumer.close()
                    return None, None
                continue
            if msg.error():
                consumer.close()
                raise KafkaError(msg.error())
            key = msg.key().decode() if msg.key() else None
            value = json.loads(msg.value().decode())
            consumer.close()
            return key, value
