import allure

from utils.decorators import retry
from utils.helpers import  is_brotli_response, is_deflate_response, is_gzip

@allure.feature("HTTPBin API")
@allure.story("Response Format")
class TestResponseFormats:

    @allure.title("Test Brotli")
    @allure.description("")
    @retry
    def test_brotli(self, response_formats):
        response = response_formats.get_brotli()
        assert is_brotli_response(response)

    @allure.title("Test Deflate")
    @allure.description("")
    def test_deflate(self, response_formats):
        response = response_formats.get_deflate()
        assert is_deflate_response(response)

    @allure.title("Test Deny")
    @allure.description("")
    def test_deny(self, response_formats):
        response = response_formats.get_deny()
        assert "YOU SHOULDN'T BE HERE" in response.text

    @allure.title("Test UTF8")
    @allure.description("Verify UTF8 encoded")
    def test_encoding_utf8(self, response_formats):
        response = response_formats.get_encoding_utf8()
        assert "text/html" in response.headers["Content-Type"]
        assert "utf-8" in response.headers["Content-Type"].lower()

    @allure.title("Test GZIP")
    @allure.description("Verify gzip encoded")
    def test_gzip(self, response_formats):
        response = response_formats.get_gzip()
        assert is_gzip(response)
