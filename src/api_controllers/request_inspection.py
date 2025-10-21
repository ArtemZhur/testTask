import pprint
from typing import Optional

from src.api_controllers.APIBase import Controller
from src.models.models import CacheResponse, OriginData, UserAgentHeader


class RequestInspection(Controller):
    def __init__(self):
        super().__init__()

    def get_cache(self,
                  endpoint: str = "headers",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,
                                                  response_model=CacheResponse,

        )
        pprint.pprint(response.json())
        return response.json()

    def get_ip(self,
                  endpoint: str = "ip",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,
                                                  response_model=OriginData

        )
        pprint.pprint(response.json())
        return response.json()

    def get_user_agent(self,
                  endpoint: str = "user-agent",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,
                                                  response_model=UserAgentHeader

        )
        pprint.pprint(response.json())
        return response.json()