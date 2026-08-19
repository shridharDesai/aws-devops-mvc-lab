#!/usr/bin/env python3

import sys
import urllib.request
import urllib.error


def check_health(url):
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            status_code = response.status

            print(f"Checking: {url}")
            print(f"Status: {status_code}")

            if 200 <= status_code < 400:
                print("Result: HEALTHY")
                return 0

            print("Result: UNHEALTHY")
            return 1

    except urllib.error.URLError as error:
        print(f"Checking: {url}")
        print(f"Error: {error}")
        print("Result: UNHEALTHY")
        return 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 health_check.py <URL>")
        sys.exit(1)

    sys.exit(check_health(sys.argv[1]))
