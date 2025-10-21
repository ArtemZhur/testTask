import allure
import pytest

from utils.decorators import validate_delay
from utils.helpers import gen_base64, is_valid_uuid


@allure.feature("HTTPBin API")
@allure.story("Dynamic data")
class TestRequestInspection:

    @pytest.mark.parametrize("delay", [2, 5])
    def test_post_delay(self, dynamic_data, delay):
        @validate_delay(expected_delay=delay)
        def call_api():
            dynamic_data.post_delay(delay=delay)

        call_api()

    @pytest.mark.parametrize("phrase", ["Hello"])
    def test_get_base64(self, dynamic_data, phrase):
        response = dynamic_data.get_base64(base=gen_base64(phrase))
        assert phrase in response.text


    def test_get_uuid(self, dynamic_data):
        response = dynamic_data.get_uuid()
        assert is_valid_uuid(response)
