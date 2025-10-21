import pprint

from src.api_controllers.APIBase import Controller


class DynamicData(Controller):
    def __init__(self):
        super().__init__()

    def get_base64(self,
                  base: str = "SFRUUEJJTiBpcyBhd2Vzb21l",
                  endpoint: str = "base64/{}",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:
        response = self.make_request_and_validate(endpoint=endpoint.format(base),
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )

        return response

    def post_delay(self,
                  delay: int = 1,
                  endpoint: str = "delay/{}",
                  method: str = "POST",
                  expected_status_code: int = 200) -> dict:
        response = self.make_request_and_validate(endpoint=endpoint.format(delay),
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )

        return response

    def get_uuid(self,
                  endpoint: str = "uuid",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:
        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )

        return response