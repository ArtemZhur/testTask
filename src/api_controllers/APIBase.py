import allure
import requests
from pydantic import BaseModel, ValidationError

class Controller:
    BASE_URL = "https://httpbin.org/"

    def __init__(self):
        self.session = requests.Session()

    def make_request_and_validate(self, endpoint, method, expected_status_code, response_model=None):
        with allure.step(f"Making {method} request to {endpoint}"):
            response = requests.request(method, f"{self.BASE_URL}/{endpoint.lstrip('/')}")
            allure.attach(
                f"METHOD: {method}\nURL: {response.url}\nHEADERS: {dict(response.request.headers)}\nBODY: {response.request.body or 'N/A'}",
                name="Request Details",
                attachment_type=allure.attachment_type.TEXT
            )
            allure.attach(
                f"STATUS: {response.status_code}\nHEADERS: {dict(response.headers)}\nBODY: {response.text[:1000]}...",
                name="Response Details",
                attachment_type=allure.attachment_type.JSON if response.headers.get('content-type', '').startswith(
                    'application/json') else allure.attachment_type.TEXT
            )
            assert response.status_code == expected_status_code, f"Expected {expected_status_code}, got {response.status_code}"
            if response_model:
                self.validate_response(response, response_model)

            return response

    def validate_response(
        self,
        response: requests.Response,
        response_model: BaseModel = None
    ):
        with allure.step(f"Validating {response_model.__name__} response"):
            try:
                data = response.json()
                response_model.model_validate(data)
            except ValidationError as e:
                raise AssertionError(f"Response structure validation failed: {e}")
            except ValueError:
                raise AssertionError("Response is not valid JSON")