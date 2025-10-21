import base64
import gzip
import ipaddress
import os
import uuid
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
    content_encoding = response.headers.get("Content-Encoding")
    if 'br' not in content_encoding:
        return False
    return True



def is_deflate_response(response):
    # Check if Content-Encoding header indicates Deflate
    content_encoding = response.headers.get('Content-Encoding').lower()
    if 'deflate' not in content_encoding:
        return False
    return True

def is_gzip(response):
    if response.headers.get("Content-Encoding") == "gzip":
        return True
    else:
        return False

def gen_base64(original_string):
    byte_data = original_string.encode("utf-8")
    base64_bytes = base64.b64encode(byte_data)
    return base64_bytes.decode("utf-8")



def is_valid_uuid(response, version=4):
    value = response.json()["uuid"]
    try:
        val = uuid.UUID(str(value), version=version)
    except ValueError:
        return False
    return str(val) == str(value)