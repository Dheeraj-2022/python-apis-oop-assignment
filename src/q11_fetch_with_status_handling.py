# q11_fetch_with_status_handling.py
import requests

def fetch_with_handling(url: str) -> str:
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.exceptions.HTTPError as e:
        return f"HTTP Error: {e.response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"Request failed: {str(e)}"

if __name__ == "__main__":
    print(fetch_with_handling("https://httpbin.org/status/404"))
    print(fetch_with_handling("https://httpbin.org/get"))
