import time

import requests


def check_website(url):
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=5)
        response_time = time.perf_counter() - start_time
        status = "UP" if response.ok else "DOWN"

        print(f"URL: {url}")
        print(f"Status: {status}")
        print(f"Status code: {response.status_code}")
        print(f"Response time: {response_time:.3f} seconds")

    except requests.RequestException as error:
        response_time = time.perf_counter() - start_time

        print(f"URL: {url}")
        print("Status: DOWN")
        print(f"Error: {error}")
        print(f"Failed after: {response_time:.3f} seconds")


websites = [
    "https://example.com",
    "https://does-not-exist.invalid",
]

for website in websites:
    check_website(website)
    print()
