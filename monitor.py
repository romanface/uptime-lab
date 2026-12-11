import logging
import os
import time

import requests

from database import save_check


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
        status = "UP" if response.ok else "DOWN"

        if response.ok:
            logging.info(
                "url=%s status=%s code=%s response_ms=%.0f",
                url,
                status,
                response.status_code,
                response_ms,
            )
        else:
            logging.warning(
                "url=%s status=%s code=%s response_ms=%.0f",
                url,
                status,
                response.status_code,
                response_ms,
            )

        save_check(
            url=url,
            status=status,
            status_code=response.status_code,
            response_ms=round(response_ms),
            error_type=None,
        )

    except requests.RequestException as error:
        response_ms = (time.perf_counter() - start_time) * 1000
        error_type = type(error).__name__

        logging.error(
            "url=%s status=DOWN error=%s response_ms=%.0f",
            url,
            error_type,
            response_ms,
        )

        save_check(
            url=url,
            status="DOWN",
            status_code=None,
            response_ms=round(response_ms),
            error_type=error_type,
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

        logging.info(
            "Check cycle completed; sleeping for %s seconds",
            check_interval,
        )
        time.sleep(check_interval)

except KeyboardInterrupt:
    logging.info("Monitor stopped by user")
