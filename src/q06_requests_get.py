# q06_requests_get.py
import requests

def fetch_url(url: str) -> str:
    response = requests.get(url)
    response.raise_for_status()
    return response.text

if __name__ == "__main__":
    print(fetch_url("https://httpbin.org/get"))
