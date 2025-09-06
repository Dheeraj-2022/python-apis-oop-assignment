# q08_requests_post.py
import requests

def post_json(url: str, payload: dict) -> str:
    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.text

if __name__ == "__main__":
    print(post_json("https://httpbin.org/post", {"name": "Alice", "age": 25}))
