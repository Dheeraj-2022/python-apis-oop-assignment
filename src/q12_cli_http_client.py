# q12_cli_http_client.py
import sys
import requests

def cli_http_client(args):
    if len(args) < 3:
        print("Usage: python q12_cli_http_client.py METHOD URL [KEY=VALUE ...]")
        return

    method = args[1].upper()
    url = args[2]
    params = dict(arg.split("=", 1) for arg in args[3:])

    try:
        if method == "GET":
            resp = requests.get(url, params=params)
        elif method == "POST":
            resp = requests.post(url, data=params)
        elif method == "PUT":
            resp = requests.put(url, data=params)
        elif method == "DELETE":
            resp = requests.delete(url, params=params)
        else:
            print("Unsupported method")
            return

        resp.raise_for_status()
        print(resp.text)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)

if __name__ == "__main__":
    cli_http_client(sys.argv)
