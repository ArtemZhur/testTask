import logging
import os
from typing import Union, Dict
import allure
import pytest
from dotenv import load_dotenv

from src.api_controllers.dynamic_data import DynamicData
from src.api_controllers.request_inspection import RequestInspection
from src.api_controllers.response_formats import ResponseFormats

from src.kafka.client import KafkaClient
from src.kafka.messaging import KafkaHandler
from utils.helpers import config

load_dotenv()


LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

# Configure global logging once for all tests
logging.basicConfig(
    level=getattr(logging, LOG_LEVEL, logging.INFO),
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)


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

@pytest.fixture
def dynamic_data():
    return DynamicData()

@pytest.fixture(autouse=True)
def allure_environment():
    with allure.step("Environment Setup"):
        allure.attach(f"Base URL: {os.environ.get("HTTPBIN_URL")}", name="API Base URL", attachment_type=allure.attachment_type.TEXT)
        allure.attach(f"Max Retries: {config()['retry']['max_attempts']}", name="Retry Config", attachment_type=allure.attachment_type.TEXT)


@pytest.fixture
def kafka_handler():
    client = KafkaClient(os.getenv("KAFKA_BROKER"))
    handler = KafkaHandler(client, os.getenv("KAFKA_TOPIC"))
    return handler