import logging
import os

import psycopg


database_url = os.getenv("DATABASE_URL")


def save_check(
    url,
    status,
    status_code,
    response_ms,
    error_type,
):
    if not database_url:
        logging.error("DATABASE_URL is not set")
        return

    try:
        with psycopg.connect(database_url) as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO checks (
                        url,
                        status,
                        status_code,
                        response_ms,
                        error_type
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        url,
                        status,
                        status_code,
                        response_ms,
                        error_type,
                    ),
                )

    except psycopg.Error as error:
        logging.error(
            "Database write failed error=%s",
            type(error).__name__,
        )
