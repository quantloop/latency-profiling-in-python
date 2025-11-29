import time
import math

def cpu_heavy_task(n=10_000_000):
    # CPU bound computation
    s = 0.0
    for i in range(n):
        s += math.sqrt(i) * math.sin(i)
    return s

def fake_io():
    # Simulate waiting on I/O
    time.sleep(1)

def measure():
    start_wall = time.perf_counter()
    start_cpu = time.process_time()

    cpu_heavy_task(5_000_000)
    fake_io()

    end_wall = time.perf_counter()
    end_cpu = time.process_time()

    print(f"Wall time: {(end_wall - start_wall):.3f} s")
    print(f"CPU time:  {(end_cpu - start_cpu):.3f} s")

if __name__ == "__main__":
    measure()
