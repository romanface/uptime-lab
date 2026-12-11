import logging
import os

import psycopg
from psycopg.rows import dict_row


database_url = os.getenv("DATABASE_URL")


def require_database_url():
    if not database_url:
        raise RuntimeError("DATABASE_URL is not set")

    return database_url


def save_check(
    url,
    status,
    status_code,
    response_ms,
    error_type,
):
    try:
        with psycopg.connect(require_database_url()) as connection:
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

    except (psycopg.Error, RuntimeError) as error:
        logging.error(
            "Database write failed error=%s",
            type(error).__name__,
        )


def get_latest_checks():
    with psycopg.connect(
        require_database_url(),
        row_factory=dict_row,
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    id,
                    url,
                    status,
                    status_code,
                    response_ms,
                    error_type,
                    checked_at
                FROM (
                    SELECT DISTINCT ON (url)
                        id,
                        url,
                        status,
                        status_code,
                        response_ms,
                        error_type,
                        checked_at
                    FROM checks
                    ORDER BY url, checked_at DESC
                ) AS latest
                ORDER BY url
                """
            )

            return cursor.fetchall()


def get_recent_checks(limit):
    with psycopg.connect(
        require_database_url(),
        row_factory=dict_row,
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    id,
                    url,
                    status,
                    status_code,
                    response_ms,
                    error_type,
                    checked_at
                FROM checks
                ORDER BY checked_at DESC
                LIMIT %s
                """,
                (limit,),
            )

            return cursor.fetchall()
