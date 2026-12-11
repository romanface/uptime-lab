import logging
import time
import os

import requests


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler("monitor.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)


def check_website(url):
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=5)
        response_ms = (time.perf_counter() - start_time) * 1000

        if response.ok:
            logging.info(
                "url=%s status=UP code=%s response_ms=%.0f",
                url,
                response.status_code,
                response_ms,
            )
        else:
            logging.warning(
                "url=%s status=DOWN code=%s response_ms=%.0f",
                url,
                response.status_code,
                response_ms,
            )

    except requests.RequestException as error:
        response_ms = (time.perf_counter() - start_time) * 1000

        logging.error(
            "url=%s status=DOWN error=%s response_ms=%.0f",
            url,
            type(error).__name__,
            response_ms,
        )


websites_value = os.getenv(
    "WEBSITES",
    "https://example.com",
)

websites = [
    url.strip()
    for url in websites_value.split(",")
    if url.strip()
]

check_interval = int(os.getenv("CHECK_INTERVAL", "10"))

try:
    while True:
        logging.info("Starting check cycle")

        for website in websites:
            check_website(website)

        logging.info("Check cycle completed; sleeping for %s seconds", check_interval)
        time.sleep(check_interval)

except KeyboardInterrupt:
    logging.info("Monitor stopped by user")
