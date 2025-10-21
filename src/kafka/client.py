from confluent_kafka import Producer, Consumer, KafkaError

class KafkaClient:
    def __init__(self, broker: str, group_id: str = "test-group"):
        self.broker = broker
        self.group_id = group_id

    def create_producer(self) -> Producer:
        return Producer({'bootstrap.servers': self.broker})

    def create_consumer(self, topic: str) -> Consumer:
        consumer = Consumer({
            'bootstrap.servers': self.broker,
            'group.id': self.group_id,
            'auto.offset.reset': 'earliest'
        })
        consumer.subscribe([topic])
        return consumer
