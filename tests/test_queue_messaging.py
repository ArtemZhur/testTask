import json
import logging
import os

import allure

from src.data.data_generator import generate_test_message
from utils.helpers import config


@allure.feature("Kafka Messaging")
@allure.story("Publish and consume test messages")
def test_publish_consume_generated_message(kafka_handler):
    # Generate message
    with allure.step("Generate test message"):
        msg = generate_test_message()
        key = msg["email"]
        value = msg

    # Publish message
    with allure.step(f"Publish message to topic '{os.getenv("KAFKA_TOPIC")}' with key '{key}'"):
        kafka_handler.publish(key, value)

    # Consume message
    with allure.step(f"Consume message from topic '{os.getenv("KAFKA_TOPIC")}'"):
        consumed_key, consumed_value = kafka_handler.consume(timeout=10)

    # Assertions
    with allure.step("Verify consumed message key and value"):
        allure.attach(json.dumps(value, indent=2), name="Published message", attachment_type=allure.attachment_type.JSON)
        allure.attach(json.dumps(consumed_value, indent=2), name="Consumed message", attachment_type=allure.attachment_type.JSON)
        assert consumed_key == key
        assert consumed_value == value
