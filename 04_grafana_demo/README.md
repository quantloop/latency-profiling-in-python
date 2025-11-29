## ⚡ Latency Profiling Demo (Prometheus + Grafana)

This directory includes a fully-bootstrapped environment used in the article
[Latency Profiling in Python: From Code Bottlenecks to Observability](https://quant.engineering/latency-profiling-in-python)

It launches:
- a Python server exposing Prometheus metrics
- a client generating load
- Prometheus scraping the server
- Grafana with a pre-configured dashboard

all connected automatically via Docker Compose

## 🚀 Run the full demo

```bash
./run.sh
```

## URLs

- Prometheus: [http://localhost:9090](http://localhost:9090)
- Grafana: [http://localhost:3000](http://localhost:3000) (admin / admin)
- Metrics: [http://localhost:8000/metrics](http://localhost:8000/metrics)

## What you get

- live request-latency histograms
- p50 / p90 / p99 quantiles
- real-time load testing
- ready-to-extend observability pipeline
