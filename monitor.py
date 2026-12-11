import time

import requests


url = input("Enter website URL: ")

start_time = time.perf_counter()

try:
    response = requests.get(url, timeout=5)
    response_time = time.perf_counter() - start_time

    print(f"URL: {url}")
    print("Status: UP")
    print(f"Status code: {response.status_code}")
    print(f"Response time: {response_time:.3f} seconds")

except requests.RequestException as error:
    response_time = time.perf_counter() - start_time

    print(f"URL: {url}")
    print("Status: DOWN")
    print(f"Error: {error}")
    print(f"Failed after: {response_time:.3f} seconds")
