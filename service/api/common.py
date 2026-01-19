from aaf.util.crypto.md5 import encrypt
from aaf.core.request.httpRequests import Http, Method


def md5_password(password):
    return encrypt(password)


def create_http_client(obj):
    http = Http(obj, allow_redirects=True)
    http.set_headers({"Content-Type": "application/json"})
    obj.http_client = http
    return obj.http_client


def close_http_client(obj):
    if hasattr(obj, 'http_client'):
        obj.http_client.close()
