# smoke_tests.py
import importlib

files = [
    "q01_oop_book_basics",
    "q02_oop_encapsulation",
    "q03_oop_inheritance",
    "q04_oop_polymorphism",
    "q05_oop_all_in_one",
    "q06_requests_get",
    "q07_requests_get_params",
    "q08_requests_post",
    "q09_requests_put_delete",
    "q10_http_status_classifier",
    "q11_fetch_with_status_handling",
    "q12_cli_http_client",
]

for f in files:
    try:
        importlib.import_module(f"src.{f}")
        print(f"✅ {f} imported successfully")
    except Exception as e:
        print(f"❌ {f} failed: {e}")
