import os
import threading
import time
from typing import Union, Dict

import allure
import pytest

from src.api_controllers.request_inspection import RequestInspection
from src.api_controllers.response_formats import ResponseFormats
from dotenv import load_dotenv

from src.kafka.client import KafkaClient
from src.kafka.messaging import KafkaHandler
from src.metrics_server import TEST_COUNTER, TEST_DURATION, start_metrics
from utils.helpers import config
from prometheus_client import CollectorRegistry, Histogram, push_to_gateway, start_http_server
from prometheus_client import Counter, Histogram

def pytest_metrics_add_labels(session: pytest.Session, exitstatus: Union[int, pytest.ExitCode]) -> Dict[str, str]:
    """Add custom labels to all metrics."""
    return {
        "suite": "my-tests",  # e.g., from env or git branch
        "run_id": f"run_{session.testsuiteid}"  # Unique per run
    }

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture and label per-test duration."""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        # Access duration from rep.duration (seconds)
        # The plugin auto-exports this; you can add custom hist here if needed
        pass


@pytest.fixture
def request_inspection():
    return RequestInspection()

@pytest.fixture
def response_formats():
    return ResponseFormats()

@pytest.fixture(scope="session")
def base_url():
    return config()['api']['base_url']

@pytest.fixture()
def queue_name():
    return os.getenv('QUEUE_NAME')

@pytest.fixture(autouse=True)
def allure_environment():
    with allure.step("Environment Setup"):
        allure.attach(f"Base URL: {config()['api']['base_url']}", name="API Base URL", attachment_type=allure.attachment_type.TEXT)
        allure.attach(f"Max Retries: {config()['retry']['max_attempts']}", name="Retry Config", attachment_type=allure.attachment_type.TEXT)


@pytest.fixture
def kafka_handler():
    client = KafkaClient(os.getenv("KAFKA_BROKER"))
    handler = KafkaHandler(client, os.getenv("KAFKA_TOPIC"))
    return handler