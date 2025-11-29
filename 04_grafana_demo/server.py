from prometheus_client import Histogram, start_http_server
import time, random

request_latency = Histogram(
    "request_latency_seconds",
    "Request latency",
    ["endpoint"]
)

def heavy_tail_latency():
    x = random.random()

    if x < 0.80:
        # Fast path
        return random.uniform(0.005, 0.015)    # 5–15ms
    elif x < 0.97:
        # Slow path
        return random.uniform(0.03, 0.08)      # 30–80ms
    else:
        # Rare outlier
        return random.uniform(0.15, 0.4)       # 150–400ms

def handle_request():
    with request_latency.labels("/demo").time():
        time.sleep(heavy_tail_latency())

if __name__ == "__main__":
    start_http_server(8000)
    while True:
        handle_request()

