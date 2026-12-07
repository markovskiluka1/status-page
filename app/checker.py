import os
import time

import psycopg
import requests

SITES = ["https://github.com", "https://finki.ukim.mk"]


def check(url):
    try:
        r = requests.get(url, timeout=5)
        return r.ok, r.elapsed.total_seconds()
    except requests.RequestException:
        return False, None


def main():
    with psycopg.connect(os.environ["DATABASE_URL"], autocommit=True) as conn:
        while True:
            for url in SITES:
                up, seconds = check(url)
                conn.execute(
                    "INSERT INTO checks (url, up, seconds) VALUES (%s, %s, %s)",
                    (url, up, seconds),
                )
                print(url, up, seconds, flush=True)
            time.sleep(60)


if __name__ == "__main__":
    main()