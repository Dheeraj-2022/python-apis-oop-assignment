# q07_requests_get_params.py
import requests

def fetch_with_params(url: str, params: dict) -> str:
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.text

if __name__ == "__main__":
    print(fetch_with_params("https://httpbin.org/get", {"q": "python", "page": 2}))
