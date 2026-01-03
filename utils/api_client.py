import requests

BASE_URL = "http://127.0.0.1:5000"


def post(endpoint, payload):
    return requests.post(f"{BASE_URL}{endpoint}", json=payload)


def get(endpoint):
    return requests.get(f"{BASE_URL}{endpoint}")
