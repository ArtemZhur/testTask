from src.api_controllers.APIBase import Controller
import pprint

class ResponseFormats(Controller):
    def __init__(self):
        super().__init__()

    def get_brotli(self,
                  endpoint: str = "brotli",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response)
        return response

    def get_deflate(self,
                  endpoint: str = "deflate",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response

    def get_deny(self,
                  endpoint: str = "deny",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response


    def get_encoding_utf8(self,
                  endpoint: str = "encoding/utf8",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response

    def get_gzip(self,
                  endpoint: str = "gzip",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response

    def get_html(self,
                  endpoint: str = "html",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response

    def get_json(self,
                  endpoint: str = "json",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response

    def get_robots_txt(self,
                  endpoint: str = "robots.txt",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response

    def get_xml(self,
                  endpoint: str = "xml",
                  method: str = "GET",
                  expected_status_code: int = 200) -> dict:

        response = self.make_request_and_validate(endpoint=endpoint,
                                                  method=method,
                                                  expected_status_code=expected_status_code,

        )
        pprint.pprint(response.text)
        return response