import requests, time

while True:
    try:
        requests.get("http://localhost:8000/metrics")
    except:
        pass
    time.sleep(0.05)

