
import logging

from utils.helpers import config

import pytest
import allure
from utils.decorators import retry


logging.basicConfig(level=config()['logging']['level'])
logger = logging.getLogger(__name__)

@allure.feature("HTTPBin API")
@allure.story("Request Inspection")
class TestRequestInspection:

    @allure.title("Test Headers Endpoint")
    @allure.description("Verify the /headers endpoint returns valid header data")
    @pytest.mark.http
    @pytest.mark.smoke
    @pytest.mark.retry
    @retry
    def test_headers(self, request_inspection):
        with allure.step("Sending request to /headers"):
            response = request_inspection.get_cache()
            allure.attach(str(response), name="Headers Response", attachment_type=allure.attachment_type.JSON)

    @allure.title("Test IP Endpoint")
    @allure.description("Verify the /ip endpoint returns a valid IPv4 address")
    @pytest.mark.http
    @pytest.mark.retry
    @retry
    def test_ip(self, request_inspection):
        with allure.step("Sending request to /ip"):
            response = request_inspection.get_ip()
            allure.attach(str(response), name="IP Response", attachment_type=allure.attachment_type.JSON)

    @allure.title("Test User-Agent Endpoint")
    @allure.description("Verify the /user-agent endpoint returns valid User-Agent")
    @pytest.mark.http
    @pytest.mark.retry
    @retry
    def test_user_agent(self, request_inspection):
        with allure.step("Sending request to /user-agent"):
            response = request_inspection.get_user_agent()
            allure.attach(str(response), name="User-Agent Response", attachment_type=allure.attachment_type.JSON)
