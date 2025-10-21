import gzip
import ipaddress
import os
import zlib
import brotli
import yaml


def config():
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)
    for section in config:
        for key in config[section]:
            value = config[section][key]
            if isinstance(value, str) and value.startswith('${') and value.endswith('}'):
                env_key = value[2:-1].split(':')[0]
                default = value[2:-1].split(':')[1] if ':' in value[2:-1] else None
                config[section][key] = os.getenv(env_key, default)
    return config


def is_valid_ipv4(ip):
    try:
        ipaddress.IPv4Address(ip)
        return True
    except ipaddress.AddressValueError:
        return False


def is_brotli_response(response):
    # Check if Content-Encoding header indicates Brotli
    content_encoding = response.headers.get('Content-Encoding', '').lower()
    if 'br' not in content_encoding:
        return False

    try:
        # Attempt to decompress the response content
        decompressed_data = brotli.decompress(response.content)
        return True
    except brotli.error:
        return False


def is_deflate_response(response):
    # Check if Content-Encoding header indicates Deflate
    content_encoding = response.headers.get('Content-Encoding', '').lower()
    if 'deflate' not in content_encoding:
        return False

    try:
        # Attempt to decompress the response content
        decompressed_data = zlib.decompress(response.content)
        return True
    except zlib.error:
        return False

def is_gzip(response):
    if response.headers.get("Content-Encoding") == "gzip":
        decompressed = gzip.decompress(response.content)
        if b"UTF-8 demonstration" in decompressed:
            return True
        return False
    else:
        return False
