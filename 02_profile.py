import asyncio
import time
import json
import math
import random
import aiohttp
import sys

# --- Simulated CPU-bound work ---
def heavy_compute(n):
    s = 0
    for i in range(n):
        a = math.sqrt(i)
        b = math.sin(i)
        s += a + b
    return s

# --- Simulated I/O-bound work ---
async def fetch_json(session, url):
    async with session.get(url) as resp:
        return await resp.json()

# --- Mixed workload ---
async def process_batch(batch_size=5):
    # 1. CPU-bound prep
    data = [heavy_compute(15000) for _ in range(batch_size)]

    # 2. I/O-bound phase
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(
            *[fetch_json(session, f"https://httpbin.org/delay/{random.uniform(0.2, 0.6)}")
              for _ in range(batch_size)]
        )

    # 3. Serialization overhead
    _ = json.dumps(results)
    return sum(data)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "mixed"
    if mode == "cpu":
        heavy_compute(5000000)
    elif mode == "io":
        asyncio.run(process_batch(batch_size=2))
    else:
        asyncio.run(process_batch())
