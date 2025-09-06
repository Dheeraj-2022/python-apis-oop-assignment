# q10_http_status_classifier.py
def classify_status(status_code: int) -> str:
    if 100 <= status_code < 200:
        return "Informational"
    elif 200 <= status_code < 300:
        return "Success"
    elif 300 <= status_code < 400:
        return "Redirection"
    elif 400 <= status_code < 500:
        return "Client Error"
    elif 500 <= status_code < 600:
        return "Server Error"
    else:
        return "Unknown"

if __name__ == "__main__":
    for code in [200, 301, 404, 500, 123]:
        print(code, ":", classify_status(code))
