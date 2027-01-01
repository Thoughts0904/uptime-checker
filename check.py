import requests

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
            print(url, state, response.status_code, ms, "ms")
        except requests.exceptions.RequestException:
            print(url, "DOWN")