# q09_requests_put_delete.py
import requests

def update_resource(url: str, payload: dict) -> str:
    response = requests.put(url, json=payload)
    response.raise_for_status()
    return response.text

def delete_resource(url: str) -> str:
    response = requests.delete(url)
    response.raise_for_status()
    return response.text

if __name__ == "__main__":
    print(update_resource("https://httpbin.org/put", {"task": "update"}))
    print(delete_resource("https://httpbin.org/delete"))
