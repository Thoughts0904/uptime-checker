import requests
import sys

print(f"{'SITE':<40}{'STATE':<8}{'CODE':<6}TIME")
any_down = False
with open("sites.txt") as file:
    for line in file:
        url = line.strip()
        if not url:
            continue
        try:
            response = requests.get(url, timeout=5, headers={"User-Agent": "uptime-checker/1.0 (https://github.com/Thoughts0904uptime-checker)"})
            ms = round(response.elapsed.total_seconds() * 1000)
            state = "UP"
            if response.status_code >= 400:
                state = "DOWN"
                any_down = True
            print(f"{url:<40}{state:<8}{response.status_code:<6}{ms} ms")
        except requests.exceptions.RequestException:
            print(f"{url:<40}{'DOWN':<8}{'-':<6}-")
            any_down = True
sys.exit(1 if any_down else 0)