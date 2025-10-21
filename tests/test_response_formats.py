from http.client import responses

import requests
import pytest

import logging
import json
import xml.etree.ElementTree as ET

from utils.helpers import  is_brotli_response, is_deflate_response, is_gzip

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TestResponseFormats:

    def test_brotli(self, response_formats):
        response = response_formats.get_brotli()
        assert is_brotli_response(response)

    def test_deflate(self, response_formats):
        response = response_formats.get_deflate()
        assert is_deflate_response(response)

    def test_deny(self, response_formats):
        response = response_formats.get_deny()
        assert "YOU SHOULDN'T BE HERE" in response.text


    def test_encoding_utf8(self, response_formats):
        response = response_formats.get_encoding_utf8()
        assert "text/html" in response.headers["Content-Type"]
        assert "utf-8" in response.headers["Content-Type"].lower()

    def test_gzip(self, response_formats):
        response = response_formats.get_gzip()
        assert is_gzip(response)
